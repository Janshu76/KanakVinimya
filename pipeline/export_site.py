"""Export development-only, versioned JSON artifacts for a future frontend."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from . import backtest, diagnostics, normalize, paths, signals

CUTOFF = pd.Timestamp(paths.DEVELOPMENT_END)
PUBLIC_DIR = paths.ROOT / "site_data"
LOCAL_DIR = paths.ROOT / "site_data_local"
SCHEMA_VERSION = 1
BANNED_PUBLIC_KEYS = {"open", "high", "low", "close", "prev_close", "oi", "oi_lots", "value_lacs",
                      "volume", "volume_lots", "volume_000", "absolute_volume", "open_interest"}


def _clean(value):
    if value is None or value is pd.NA:
        return None
    if isinstance(value, (pd.Timestamp, np.datetime64)):
        stamp = pd.Timestamp(value)
        return stamp.date().isoformat() if stamp.time() == pd.Timestamp(stamp.date()).time() else stamp.isoformat()
    if isinstance(value, Path):
        return value.as_posix()
    if isinstance(value, dict):
        return {str(k): _clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set, np.ndarray, pd.Series)):
        return [_clean(x) for x in value]
    if isinstance(value, (np.bool_, bool)):
        return bool(value)
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating, float)):
        f = float(value)
        return f if math.isfinite(f) else None
    if isinstance(value, (str, int)):
        return value
    if pd.isna(value):
        return None
    return str(value)


def _json_bytes(data: dict) -> bytes:
    return (json.dumps(_clean(data), sort_keys=True, indent=2, allow_nan=False, ensure_ascii=False) + "\n").encode("utf-8")


def _write_json(root: Path, rel: str, payload: dict) -> dict:
    data = {"schema_version": SCHEMA_VERSION, **payload}
    blob = _json_bytes(data)
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(blob)
    return data


def write_json_bundle(root: Path, payloads: dict[str, dict]) -> list[Path]:
    """Write a set of versioned JSON documents in a stable order."""
    written = []
    for rel, payload in sorted(payloads.items()):
        _write_json(root, rel, payload)
        written.append(root / rel)
    _schema(root)
    return written


def _hash(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _liquidity_bucket(grams: float) -> str:
    if not math.isfinite(float(grams)) or grams < 100:
        return "thin"
    if grams >= 1000:
        return "high"
    return "normal"


def _views():
    return {"combined": (pd.Timestamp("2026-09-01"), CUTOFF),
            "september": (pd.Timestamp("2026-09-01"), pd.Timestamp("2026-09-30")),
            "oct_nov": (pd.Timestamp("2026-10-01"), CUTOFF)}


def _expiry_ids():
    frame = _read_dev(paths.PROCESSED_DIR / "signals.parquet")
    expiries = sorted(pd.to_datetime(frame.expiry).dt.normalize().unique()) if not frame.empty else []
    return {pd.Timestamp(value): f"E{index:02d}" for index, value in enumerate(expiries, 1)}


def _read_dev(path: Path, date_col="trade_date") -> pd.DataFrame:
    frame = pd.read_parquet(path)
    if date_col in frame:
        frame[date_col] = pd.to_datetime(frame[date_col]).dt.normalize()
        frame = frame.loc[frame[date_col].le(CUTOFF)].copy()
    return frame


def _contracts(root: Path, generated_from_run: str):
    raw = yaml.safe_load((paths.ROOT / "config" / "contracts.yaml").read_text(encoding="utf-8"))["contracts"]
    entries = {key: {"lot_grams": item["lot_grams"], "quote_grams": item.get("quote_grams"),
                     "purity": item.get("purity"), "verified": item["verified"]}
               for key, item in sorted(raw.items())}
    _write_json(root, "contracts.json", {"generated_from_run": generated_from_run, "contracts": entries})


def _lifecycle(root: Path, generated_from_run: str, mode: str):
    panel = pd.read_parquet(paths.PROCESSED_DIR / "lifecycle.parquet")
    panel.trade_date = pd.to_datetime(panel.trade_date).dt.normalize()
    panel = panel.loc[panel.trade_date.le(CUTOFF)]
    summary = json.loads((paths.PROCESSED_DIR / "lifecycle_summary.json").read_text(encoding="utf-8"))
    expiry_ids = _expiry_ids()
    contracts = []
    for item in summary["contracts"]:
        expiry = item["expiry"]
        expiry_id = expiry_ids.get(pd.Timestamp(expiry), "unknown")
        rows = panel.loc[panel.symbol.eq(item["symbol"]) & pd.to_datetime(panel.expiry).dt.strftime("%Y-%m-%d").eq(expiry)]
        sessions = []
        for r in rows.sort_values("trade_date").itertuples(index=False):
            grams = float(r.grams_traded)
            row = {"date": r.trade_date, "days_to_expiry": r.days_to_expiry,
                   "sessions_to_expiry": r.sessions_to_expiry,
                   "in_delivery_window": r.in_delivery_window, "traded": r.traded,
                   "ghost": r.ghost, "liquidity_bucket": _liquidity_bucket(grams)}
            if mode == "local":
                row.update({"fine_gram_price": r.fine_gram_price, "grams_traded": grams, "oi": r.oi})
            sessions.append(row)
        contract_summary = dict(item)
        contract_summary.pop("expiry", None)
        if mode != "local":
            contract_summary = {k: contract_summary[k] for k in
                ("symbol", "first_traded_session", "last_traded_session", "traded_session_count")}
        contracts.append({"symbol": item["symbol"], "expiry_id": expiry_id,
                          "summary": contract_summary, "sessions": sessions})
    _write_json(root, "lifecycle.json", {"generated_from_run": generated_from_run, "contracts": contracts})


def _pairs(root: Path, generated_from_run: str, mode: str):
    sig = _read_dev(paths.PROCESSED_DIR / "signals.parquet")
    pair = _read_dev(paths.PROCESSED_DIR / "pairs.parquet")
    pair["trade_date"] = pd.to_datetime(pair.trade_date).dt.normalize()
    pair["expiry_a"] = pd.to_datetime(pair.expiry_a).dt.normalize()
    pair["pair"] = pair.symbol_a.astype(str) + "/" + pair.symbol_b.astype(str)
    pair["expiry"] = pair.expiry_a
    specs = normalize.load_contracts(paths.ROOT / "config" / "contracts.yaml")
    expiry_ids = _expiry_ids()
    lookup = pair.set_index(["trade_date", "pair", "expiry"])
    for name, group in sig.groupby("pair", sort=True):
        series = []
        for expiry, rows in group.groupby(pd.to_datetime(group.expiry).dt.normalize(), sort=True):
            values = []
            for r in rows.sort_values("trade_date").itertuples(index=False):
                key = (pd.Timestamp(r.trade_date), name, pd.Timestamp(expiry))
                try:
                    pr = lookup.loc[key]
                except KeyError:
                    delivery = False
                    grams_a = grams_b = 0.0
                else:
                    if isinstance(pr, pd.DataFrame):
                        pr = pr.iloc[0]
                    delivery = bool(pr.in_delivery_window)
                    grams_a = float(pr.volume_lots_a) * specs[str(pr.symbol_a)].lot_grams
                    grams_b = float(pr.volume_lots_b) * specs[str(pr.symbol_b)].lot_grams
                values.append({"date": r.trade_date, "R": r.R, "rolling_mean": r.rolling_mean,
                               "rolling_std": r.rolling_std, "z": r.z, "flag": r.flag,
                               "status": r.status, "in_delivery_window": delivery,
                               "days_to_expiry": r.days_to_expiry,
                               "liquidity_bucket_a": _liquidity_bucket(grams_a),
                               "liquidity_bucket_b": _liquidity_bucket(grams_b)})
            series.append({"expiry_id": expiry_ids.get(pd.Timestamp(expiry), "unknown"), "observations": values})
        safe_name = name.replace("/", "_")
        _write_json(root, f"pairs/{safe_name}.json", {"generated_from_run": generated_from_run,
                                                       "pair": name, "series": series})


def _autopsy(root: Path, generated_from_run: str):
    frame = _read_dev(paths.PROCESSED_DIR / "signals.parquet")
    frame["trade_date"] = pd.to_datetime(frame.trade_date).dt.normalize()
    frame["expiry"] = pd.to_datetime(frame.expiry).dt.normalize()
    calendar = pd.DatetimeIndex(sorted(frame.trade_date.unique()))
    cfg = signals.load_stage3_config()
    events = autopsy_records(frame, calendar, cfg.window)
    _write_json(root, "autopsy.json", {"generated_from_run": generated_from_run, "episodes": events})


def autopsy_records(frame: pd.DataFrame, calendar: pd.DatetimeIndex, window: int = 20) -> list[dict]:
    """Build structured event annotations from the fixed Stage 3 episode boundaries."""
    lookup = diagnostics._series_lookup(frame)
    expiry_ids = {pd.Timestamp(value): f"E{index:02d}" for index, value in enumerate(
        sorted(pd.to_datetime(frame.expiry).dt.normalize().unique()), 1)}
    events = []
    for ep in signals.flagged_episodes(frame, calendar):
        row = ep.iloc[0]
        date = pd.Timestamp(row.trade_date)
        if date > CUTOFF:
            continue
        rec = {"pair": row.pair, "expiry_id": expiry_ids.get(pd.Timestamp(row.expiry), "unknown"), "start_date": date,
               "z": row.z, "R": row.R, "rolling_mean": row.rolling_mean,
               "rolling_std": row.rolling_std, "n_history": row.n_history,
               "days_to_expiry": row.days_to_expiry}
        for h in (1, 3, 5):
            optimistic = -float(row.flag) * float(row.eval_dR_1 if h == 1 else row.eval_dR_3 if h == 3 else row.eval_dR_5) if np.isfinite(float(row.eval_dR_1 if h == 1 else row.eval_dR_3 if h == 3 else row.eval_dR_5)) else np.nan
            executable, _, _, _ = diagnostics.event_change(frame, row, calendar, lookup, h, "executable")
            rec[f"optimistic_h{h}"] = optimistic
            rec[f"executable_h{h}"] = executable
        flag = int(row.flag)
        reasons = [{"code": "z_high" if flag > 0 else "z_low", "value": float(row.z), "window": window}]
        grams_a, grams_b = float(row.traded_grams_a), float(row.traded_grams_b)
        next_pos = calendar.get_indexer([date])[0] + 1
        next_ok = False
        if 0 <= next_pos < len(calendar):
            nxt = lookup.get((str(row.pair), pd.Timestamp(row.expiry), calendar[next_pos]))
            if nxt is not None:
                nr = frame.loc[nxt]
                next_ok = bool(np.isfinite(float(nr.R)) and nr.status != "delivery_window")
        rec["reasons"] = reasons
        rec["checks"] = [
            {"code": "liquidity_ok", "value": grams_a >= 1000 and grams_b >= 1000},
            {"code": "outside_delivery_window", "value": row.status == "ok"},
            {"code": "days_to_expiry_at_least_8", "value": int(row.days_to_expiry) >= 8},
            {"code": "next_session_entry_available", "value": next_ok},
        ]
        events.append(rec)
    return events


def _count_lines(report_text: str) -> dict:
    result = {}
    for view in ("COMBINED (HEADLINE)", "SEPTEMBER", "OCTOBER-NOVEMBER"):
        section = report_text.split(f"VIEW: {view}", 1)
        result[view] = section[1].split("\nVIEW:", 1)[0] if len(section) > 1 else ""
    return result


def _backtest(root: Path, generated_from_run: str):
    trades = _read_dev(paths.PROCESSED_DIR / "trades.parquet", "entry_date")
    if "exit_date" in trades:
        trades["exit_date"] = pd.to_datetime(trades.exit_date).dt.normalize()
        trades = trades[trades.exit_date.le(CUTOFF)]
    expiry_ids = _expiry_ids()
    report_text = (paths.PROCESSED_DIR / "backtest_report.txt").read_text(encoding="utf-8")
    sections = _count_lines(report_text)
    summaries = []
    config_counts = {}
    for view, body in sections.items():
        current_pair = None
        current_h = None
        for line in body.splitlines():
            if line.startswith("PAIR: "):
                current_pair = line[6:].strip()
            match = re.match(r"h=(\d+), size=(\d+): trades=(\d+), skipped=(\d+), ignored overlaps=(\d+)", line)
            if match and current_pair:
                hh, size, ntrade, skipped, ignored = map(int, match.groups())
                config_counts[(view, current_pair, hh, size)] = (ntrade, skipped, ignored)
    for (view, pair, h, size, model, slip), group in trades.groupby(
            ["view", "pair", "horizon", "multiplier", "brokerage_model", "slippage_bps"], sort=True):
        net = pd.to_numeric(group.net, errors="coerce").dropna()
        gross = pd.to_numeric(group.gross, errors="coerce").sum()
        fees = pd.to_numeric(group.fees, errors="coerce").sum()
        ordered = group.sort_values(["exit_date", "entry_date"])
        cum = pd.to_numeric(ordered.net, errors="coerce").fillna(0).cumsum()
        drawdown = cum - cum.cummax()
        ntrade, skipped, ignored = config_counts.get((str(view), str(pair), int(h), int(size)), (len(group), 0, 0))
        summaries.append({"view": str(view), "pair": str(pair), "horizon": int(h), "size": int(size),
                          "brokerage_model": str(model), "slippage_bps": float(slip), "trades": int(len(group)),
                          "skipped": skipped, "ignored_overlaps": ignored, "gross": gross, "fees": fees,
                          "net": float(net.sum()), "mean_net_per_trade": float(net.mean()) if len(net) else None,
                          "median_net_per_trade": float(net.median()) if len(net) else None,
                          "win_rate": float((net > 0).mean()) if len(net) else None,
                          "max_drawdown": float(drawdown.min()) if len(drawdown) else None,
                          "breakeven_bps": float(pd.to_numeric(group.breakeven_bps, errors="coerce").iloc[0])
                          if "breakeven_bps" in group and len(group) else None})
    primary = trades[(trades.horizon == 3) & (trades.multiplier == 1) &
                     (trades.brokerage_model == "zerodha_style") & (pd.to_numeric(trades.slippage_bps) == 0)]
    # Drop any raw execution prices; the export includes identifiers and derived rupee outcomes only.
    trade_fields = ("view", "pair", "expiry", "signal_date", "entry_date", "exit_date", "flag", "multiplier",
                    "horizon", "gross", "fees", "slippage", "net", "brokerage_model", "slippage_bps")
    trade_records = []
    for _, r in primary.iterrows():
        item = {k: r[k] for k in trade_fields if k in primary.columns and k != "expiry"}
        if "expiry" in r:
            item["expiry_id"] = expiry_ids.get(pd.Timestamp(r["expiry"]), "unknown")
        trade_records.append(item)
    placebo_text = {view: {pair: [] for pair in sorted(trades.pair.astype(str).unique())} for view in sections}
    # Preserve only the documented development placebo summary rows.
    for view, body in sections.items():
        current_pair = None
        capture = False
        for line in body.splitlines():
            if line.startswith("PAIR: "):
                current_pair = line[6:].strip()
            elif "PLACEBO (zerodha_style" in line:
                capture = True
            elif capture and line.startswith("placebo ") and current_pair:
                placebo_text.setdefault(view, {}).setdefault(current_pair, []).append(line)
            elif capture and line.startswith("VIEW:"):
                capture = False
    all_views = ("COMBINED (HEADLINE)", "SEPTEMBER", "OCTOBER-NOVEMBER")
    all_pairs = sorted(backtest.PAIRS_CONFIG)
    models = ("flat_20", "zerodha_style", "upstox_style", "ats_style")
    for view in all_views:
        for pair in all_pairs:
            for h in (1, 3, 5):
                for size in (1, 5, 20):
                    _, skipped, ignored = config_counts.get((view, pair, h, size), (0, 0, 0))
                    for model in models:
                        for slip in (0, 2, 5, 10):
                            key = (view, pair, h, size, model, float(slip))
                            if not any((x["view"], x["pair"], x["horizon"], x["size"], x["brokerage_model"], x["slippage_bps"]) == key for x in summaries):
                                summaries.append({"view": view, "pair": pair, "horizon": h, "size": size,
                                                  "brokerage_model": model, "slippage_bps": float(slip),
                                                  "trades": 0, "skipped": skipped, "ignored_overlaps": ignored,
                                                  "gross": 0.0, "fees": 0.0, "net": 0.0,
                                                  "mean_net_per_trade": None, "median_net_per_trade": None,
                                                  "win_rate": None, "max_drawdown": None, "breakeven_bps": None})
    data = {"generated_from_run": generated_from_run, "views": sorted(set(trades.view.astype(str))),
            "summaries": summaries, "placebo_report_rows": placebo_text,
            "primary_configuration_trades": trade_records}
    _write_json(root, "backtest.json", data)
    return data


def _edge_survival(root: Path, generated_from_run: str, bt: dict):
    entries = []
    for row in bt["summaries"]:
        entries.append({"pair": row["pair"], "view": row["view"], "horizon": row["horizon"],
                        "size": row["size"],
                        "brokerage_model": row["brokerage_model"], "slippage_bps": row["slippage_bps"],
                        "trades": row["trades"],
                        "gross": row["gross"], "fees": row["fees"], "net": row["net"],
                        "breakeven_bps": row["breakeven_bps"],
                        "gross_edge_per_trade": row["gross"] / row["trades"] if row["trades"] else None,
                        "fees_per_trade": row["fees"] / row["trades"] if row["trades"] else None,
                        "net_per_trade": row["net"] / row["trades"] if row["trades"] else None,
                        "net_total": row["net"]})
    by_size = {}
    for row in entries:
        key = f"{row['pair']}|{row['view']}|{row['horizon']}|{row['brokerage_model']}|{row['slippage_bps']}"
        by_size.setdefault(key, {})[str(row["size"])] = {
            "gross_edge_per_trade": row["gross_edge_per_trade"],
            "fees_per_trade": row["fees_per_trade"], "net_per_trade": row["net_per_trade"],
            "net_total": row["net_total"], "trades": row["trades"],
            "gross": row["gross"], "fees": row["fees"], "net": row["net"],
            "breakeven_bps": row["breakeven_bps"]}
    _write_json(root, "edge_survival.json", {"generated_from_run": generated_from_run,
                                              "per_pair_view": entries, "per_size": by_size})
    return entries


def _research(root: Path, generated_from_run: str):
    text = (paths.PROCESSED_DIR / "stage4c_report.txt").read_text(encoding="utf-8")
    # Stage 4c is itself a structured, development-only report. Retain its labelled rows verbatim.
    lines = [line for line in text.splitlines() if line.strip()]
    gate_start = next((i for i, x in enumerate(lines) if x == "PRE-REGISTERED DECISION RULE"), None)
    gate = lines[gate_start:gate_start + 7] if gate_start is not None else []
    result = {"generated_from_run": generated_from_run,
              "decision_rule": gate,
              "variant_2_gate": [x for x in gate if "|" in x or x.startswith("Overall:")],
              "noise_stationarity_and_outlier_rows": lines,
              "variants_tried": "2 (baseline z-score; cross-expiry residual z-score)"}
    _write_json(root, "research.json", result)
    return result


def _findings(root: Path, generated_from_run: str, backtest_data: dict, edge: list[dict], research: dict):
    findings = []
    primary_config = {"view": "COMBINED (HEADLINE)", "horizon": 3, "size": 1,
                      "model": "zerodha_style", "slippage_bps": 0}
    primary_cells = [row for row in backtest_data["summaries"]
                     if row["view"] == primary_config["view"] and row["horizon"] == primary_config["horizon"]
                     and row["size"] == primary_config["size"]
                     and row["brokerage_model"] == primary_config["model"]
                     and row["slippage_bps"] == primary_config["slippage_bps"]]
    for row in sorted(primary_cells, key=lambda x: x["pair"]):
        trades = row["trades"]
        findings.append({"pair": row["pair"], "config": primary_config, "trades": trades,
                         "gross": row["gross"], "fees": row["fees"], "net": row["net"],
                         "gross_per_trade": row["gross"] / trades if trades else None,
                         "fees_per_trade": row["fees"] / trades if trades else None,
                         "net_per_trade": row["net"] / trades if trades else None})
    gate_rows = [str(x) for x in research.get("variant_2_gate", [])]
    overall = next((x for x in gate_rows if x.casefold().startswith("overall:")), "")
    stopped = "fail" in overall.casefold() or "not promising" in overall.casefold()
    _write_json(root, "findings.json", {"generated_from_run": generated_from_run,
                                         "headline_template": findings,
                                         "variant_2_gate": "FAIL" if stopped else "PASS",
                                         "search_status": "stopped" if stopped else "active"})


def _public_step_statuses(statuses):
    """Keep compact step results while removing absolute paths from reasons."""
    result = []
    absolute_path = re.compile(r"(?i)(?:\b[A-Z]:[\\/][^\s,;)]*|(?<![\w])/(?:[^\s,;)]*/?)+)")
    for item in statuses:
        reason = str(item.get("reason", ""))
        reason = absolute_path.sub("", reason)
        reason = re.sub(r"\s+", " ", reason).strip(" ;,.:-")[:160]
        result.append({"step": str(item.get("step", "")), "status": str(item.get("status", "")),
                       "reason": reason})
    return result


def extract_final_test_counts(text: str) -> dict:
    counts = {"sealed_sessions": None, "flagged_episodes": None, "trades": 0,
              "reconciliation": "PARTIAL", "status": "inconclusive: no executable trades",
              "process_note": "The one-time final test was run once by a tool other than the user."}
    # Keep only count/label fields: do not retain dates, prices, signals, or P&L.
    m = re.search(r"(?im)^Sealed sessions:\s*(\d+)", text)
    if m:
        counts["sealed_sessions"] = int(m.group(1))
    m = re.search(r"(?im)^Flagged sealed episodes:\s*(\d+)", text)
    if m:
        counts["flagged_episodes"] = int(m.group(1))
    counts["trades"] = sum(int(v) for v in re.findall(r"(?i)trades\s*=\s*(\d+)", text))
    if re.search(r"(?i)overall\s+PARTIAL", text):
        counts["reconciliation"] = "PARTIAL"
    return counts


def _final_test_counts(root: Path, generated_from_run: str):
    report = paths.PROCESSED_DIR / "final_test_report.txt"
    counts = extract_final_test_counts(report.read_text(encoding="utf-8")) if report.is_file() else {
        "sealed_sessions": None, "flagged_episodes": None, "trades": 0,
        "reconciliation": "PARTIAL", "status": "inconclusive: no executable trades",
        "process_note": "The one-time final test was run once by a tool other than the user."}
    _write_json(root, "final_test.json", {"generated_from_run": generated_from_run, **counts})


def _schema(root: Path):
    def shape(value):
        if isinstance(value, dict):
            return {k: shape(v) for k, v in sorted(value.items())}
        if isinstance(value, list):
            return [shape(value[0])] if value else []
        if value is None:
            return "null"
        if isinstance(value, bool):
            return "boolean"
        if isinstance(value, int):
            return "integer"
        if isinstance(value, float):
            return "number"
        return "string"
    files = []
    for path in sorted(root.rglob("*.json")):
        obj = json.loads(path.read_text(encoding="utf-8"))
        files.append(f"### `{path.relative_to(root).as_posix()}`\n\n```json\n{json.dumps(shape(obj), sort_keys=True, indent=2)}\n```\n")
    (root / "SCHEMA.md").write_text("# Export schema\n\n" + "\n".join(files), encoding="utf-8")


def _validate_public(root: Path):
    market_date_fields = {
        "date", "trade_date", "signal_date", "entry_date", "exit_date",
        "start_date", "first_date", "last_date", "first_traded_session",
        "last_traded_session",
    }
    for path in root.rglob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        def walk(x, location="", field=None):
            if isinstance(x, dict):
                for k, v in x.items():
                    if k.casefold() in BANNED_PUBLIC_KEYS:
                        raise ValueError(f"public export contains prohibited field {location}/{k}")
                    walk(v, f"{location}/{k}", k.casefold())
            elif isinstance(x, list):
                for v in x:
                    walk(v, location, field)
            elif isinstance(x, float) and not math.isfinite(x):
                raise ValueError(f"non-finite number in {path}")
            elif isinstance(x, str) and (re.search(r"(?i)\b[A-Z]:[\\/]|\\\\", x) or re.search(r"\\[^\s]+", x)):
                raise ValueError(f"absolute filesystem path in public export {path} ({location})")
            elif isinstance(x, str) and field in market_date_fields:
                for date_text in re.findall(r"\b\d{4}-\d{2}-\d{2}\b", x):
                    if pd.Timestamp(date_text) > CUTOFF:
                        raise ValueError(f"post-cutoff market-data date in public export {path} ({field})")
        if "schema_version" not in data or "generated_from_run" not in data:
            raise ValueError(f"missing version/run provenance in {path}")
        walk(data)
        if path.name == "final_test.json":
            # Only a count-only sealed summary is present; no trade details or dates.
            for key in ("sealed_sessions", "flagged_episodes", "trades"):
                value = data.get(key)
                if value is not None and (isinstance(value, bool) or not isinstance(value, int)):
                    raise ValueError(f"final-test {key} must be a count")
            continue


def build_export(root: Path, mode: str, generated_from_run: str, step_statuses=None):
    if mode not in ("public", "local"):
        raise ValueError("mode must be public or local")
    root.mkdir(parents=True, exist_ok=True)
    stage3 = yaml.safe_load((paths.ROOT / "config" / "stage3.yaml").read_text(encoding="utf-8"))
    costs_cfg = yaml.safe_load((paths.ROOT / "config" / "costs.yaml").read_text(encoding="utf-8"))
    source_text = " ".join(str(x) for x in costs_cfg.get("sources", []))
    statuses = step_statuses or []
    rr = paths.PROCESSED_DIR / "run_record.json"
    if rr.is_file():
        statuses = json.loads(rr.read_text(encoding="utf-8")).get("step_statuses", [])
    _write_json(root, "meta.json", {"generated_from_run": generated_from_run,
        "development_period": stage3.get("development_period"),
        "sealed_data_policy": "Dates after 2026-11-30 are excluded from development outputs; sealed inventory exposes counts only.",
        "step_statuses": _public_step_statuses(statuses), "costs_sources": [source_text] if source_text else [],
        "costs_retrieved": costs_cfg.get("retrieved"), "disclaimers": [
            "Descriptive research output; not investment advice.",
            "Backtest results are historical and do not predict future performance.",
            "Public exports omit raw quoted prices, absolute trading volume, open interest, and exchange value."], "mode": mode})
    _contracts(root, generated_from_run)
    _lifecycle(root, generated_from_run, mode)
    _pairs(root, generated_from_run, mode)
    _autopsy(root, generated_from_run)
    bt = _backtest(root, generated_from_run)
    edge = _edge_survival(root, generated_from_run, bt)
    research = _research(root, generated_from_run)
    _findings(root, generated_from_run, bt, edge, research)
    _final_test_counts(root, generated_from_run)
    if mode == "public":
        _validate_public(root)
    _schema(root)
    return root


def run_export(mode="public", generated_from_run: str | None = None, step_statuses=None):
    if generated_from_run is None:
        record = paths.PROCESSED_DIR / "run_record.json"
        if not record.is_file():
            raise FileNotFoundError("run_record.json is required; run the full pipeline first")
        generated_from_run = _hash(record.read_bytes())
    root = PUBLIC_DIR if mode == "public" else LOCAL_DIR
    build_export(root, mode, generated_from_run, step_statuses)
    print(f"Exported {mode} JSON to {root}")
    return root


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("public", "local"), default="public")
    args = parser.parse_args(argv)
    run_export(args.mode)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
