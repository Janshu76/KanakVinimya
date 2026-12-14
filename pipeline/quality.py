"""Development-only data quality report assembled from existing pipeline outputs."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import paths, reconcile, validate

OUT_TXT = paths.PROCESSED_DIR / "data_quality_report.txt"
OUT_JSON = paths.PROCESSED_DIR / "data_quality_report.json"
CUTOFF = pd.Timestamp(paths.DEVELOPMENT_END)


def _sha(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def inventory_bhavcopies(files) -> dict:
    """Hash development inputs while retaining sealed inputs as a count only."""
    development, sealed = paths.split_development_and_sealed(files)
    def identity(p):
        try:
            return p.resolve().relative_to(paths.ROOT.resolve()).as_posix()
        except ValueError:
            return str(p.resolve())
    return {"development_bhavcopies": [{"path": identity(p), "sha256": _sha(p)} for p in development],
            "sealed_bhavcopy_count": len(sealed)}


def build_quality(dataset_path=paths.PROCESSED_DIR / "gold_all.parquet",
                  normalized_path=paths.PROCESSED_DIR / "gold_normalized.parquet",
                  pairs_path=paths.PROCESSED_DIR / "pairs.parquet",
                  reference_path: Path | None = None) -> dict:
    data = pd.read_parquet(dataset_path)
    data["trade_date"] = pd.to_datetime(data.trade_date).dt.normalize()
    data = data.loc[data.trade_date.le(CUTOFF)].copy()
    if data.empty:
        raise ValueError("no development rows in dataset")
    report_path = paths.discover_reference(reference_path)
    ref = reconcile.load_reference(report_path)
    rec = reconcile.reconcile(report_path, dataset_path)
    _, _, _, _, compared = reconcile.compare_details(ref, data)
    day_rows = []
    for day, grp in data.groupby("trade_date", sort=True):
        hit = compared.loc[pd.to_datetime(compared.trade_date).dt.normalize().eq(day)]
        matched = int(hit["_merge"].eq("both").sum() - (hit["_merge"].eq("both") &
                    ((hit.ref_lots != hit.lots) | ((hit.ref_value - hit.value).abs() > reconcile.VALUE_TOL))).sum())
        total = int(len(hit))
        day_rows.append({"date": day.date().isoformat(), "rows": int(len(grp)), "matched": matched, "total": total})

    checks = []
    unknown = set(data.symbol.astype(str)) - set(validate.yaml.safe_load((paths.ROOT / "config/contracts.yaml").read_text())["contracts"])
    checks.append({"name": "all symbols are in config", "passed": not unknown, "detail": sorted(unknown)})
    dups = int(data.duplicated(["symbol", "expiry", "trade_date"]).sum())
    checks.append({"name": "no duplicate contract-day rows", "passed": dups == 0, "detail": dups})
    cfg = validate.yaml.safe_load((paths.ROOT / "config/contracts.yaml").read_text())["contracts"]
    traded = data.loc[data.traded.astype(bool)].copy()
    traded["implied_lot_g"] = traded.volume_000 * 1000 / traded.volume_lots
    traded["cfg_lot_g"] = traded.symbol.map({k: v["lot_grams"] for k, v in cfg.items()})
    bad_lots = int(((traded.implied_lot_g - traded.cfg_lot_g).abs() > 1e-6).sum())
    checks.append({"name": "implied lot size == config lot size", "passed": bad_lots == 0, "detail": bad_lots})
    ghosts = data.loc[~data.traded.astype(bool)]
    ghost_ok = bool(ghosts[["open", "high", "low"]].isna().all().all() and (ghosts.close == ghosts.prev_close).all())
    checks.append({"name": "no-trade rows look like carried-forward prices", "passed": ghost_ok, "detail": int(len(ghosts))})
    range_ok = bool(((traded.low <= traded.close) & (traded.close <= traded.high)).all())
    checks.append({"name": "traded rows: low <= close <= high", "passed": range_ok, "detail": None})
    checks.append({"name": "all closes are positive", "passed": bool((data.close > 0).all()), "detail": None})
    expiry_ok = bool((pd.to_datetime(data.expiry) >= data.trade_date).all())
    checks.append({"name": "expiry is on/after trade date", "passed": expiry_ok, "detail": None})

    ghost_share = {}
    for symbol, grp in data.groupby("symbol", sort=True):
        ghost_share[str(symbol)] = {"ghost_rows": int((~grp.traded.astype(bool)).sum()), "rows": int(len(grp)),
                                    "share": float((~grp.traded.astype(bool)).mean())}
    inventory, _ = paths.discover_bhavcopies()
    input_inventory = inventory_bhavcopies(inventory)
    def identity(p):
        try:
            return p.resolve().relative_to(paths.ROOT.resolve()).as_posix()
        except ValueError:
            return str(p.resolve())
    normalized = pd.read_parquet(normalized_path)
    pair_frame = pd.read_parquet(pairs_path)
    for frame in (normalized, pair_frame):
        if "trade_date" in frame:
            frame.drop(frame.index[pd.to_datetime(frame.trade_date).gt(CUTOFF)], inplace=True)
    unchecked_gold_expiries = set()
    contracts = validate.yaml.safe_load((paths.ROOT / "config/contracts.yaml").read_text())["contracts"]
    for symbol, expiry in sorted(set(zip(data.symbol, pd.to_datetime(data.expiry)))):
        applies = contracts.get(symbol, {}).get("spec_applies_from_expiry")
        if symbol == "GOLD" and applies is not None and expiry < pd.Timestamp(applies):
            unchecked_gold_expiries.add(pd.Timestamp(expiry))
    spec_warnings = ([f"[WARN] GOLD: {len(unchecked_gold_expiries)} development expiry group(s) precede the "
                      "verified specification's applicability; the specification document has not been checked."]
                     if unchecked_gold_expiries else [])
    limitations = ["Descriptive research output; not investment advice.",
                   "Historical sample covers the configured development period only.",
                   "Ghost rows are carried-forward marks and are excluded from price analysis.",
                   "No inference about execution, market impact, or future performance is made."]
    return {"period": {"start": str(data.trade_date.min().date()), "end": str(min(data.trade_date.max(), CUTOFF).date())},
            "per_day": day_rows, "trading_days": len(day_rows), "rows": int(len(data)),
            "ghost_share_by_symbol": ghost_share, "validation_checks": checks,
            "reconcile": {"exit_code": rec.exit_code, "output": rec.output,
                          "per_day": [{"date": x["date"], "matched": x["matched"], "total": x["total"]} for x in day_rows]},
            "input_inventory": {"development_bhavcopies": input_inventory["development_bhavcopies"],
                                "reference": {"path": identity(report_path), "sha256": _sha(report_path)},
                                "sealed_bhavcopy_count": input_inventory["sealed_bhavcopy_count"]},
            "unverified_spec_warnings": sorted(set(spec_warnings)), "limitations": limitations}


def write_quality(report: dict, txt_path=OUT_TXT, json_path=OUT_JSON) -> None:
    Path(json_path).write_text(json.dumps(report, sort_keys=True, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    lines = ["DEVELOPMENT DATA QUALITY REPORT", f"Period: {report['period']['start']} to {report['period']['end']}",
             f"Trading days: {report['trading_days']} | rows: {report['rows']}", "", "Per-day rows and reconciliation:"]
    lines.extend(f"{x['date']} | rows={x['rows']} | matched={x['matched']}/{x['total']}" for x in report["per_day"])
    lines += ["", "Ghost rows by symbol:"]
    lines.extend(f"{symbol} | {v['ghost_rows']}/{v['rows']} | share={v['share']:.6f}" for symbol, v in report["ghost_share_by_symbol"].items())
    lines += ["", "Validation checks:"]
    lines.extend(f"{'PASS' if x['passed'] else 'FAIL'} | {x['name']} | {x['detail']}" for x in report["validation_checks"])
    lines += ["", "Bhavcopy inputs (development only):"]
    lines.extend(f"{x['path']} | sha256={x['sha256']}" for x in report["input_inventory"]["development_bhavcopies"])
    lines.append(f"Sealed-file inventory: {report['input_inventory']['sealed_bhavcopy_count']} files (count only)")
    lines.append(f"Reference: {report['input_inventory']['reference']['path']} | sha256={report['input_inventory']['reference']['sha256']}")
    lines += ["", "Unverified specification warnings:", *(report["unverified_spec_warnings"] or ["none"]), "", "Limitations:", *[f"- {x}" for x in report["limitations"]]]
    Path(txt_path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_quality(reference_path: Path | None = None):
    report = build_quality(reference_path=reference_path)
    write_quality(report)
    print(f"Saved development data quality report -> {OUT_TXT}")
    return report


if __name__ == "__main__":
    run_quality()
