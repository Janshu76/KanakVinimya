"""Reconcile built bhavcopy totals with the uniquely discovered MCX report."""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from io import StringIO
from pathlib import Path

import pandas as pd

from . import paths

DATA = paths.PROCESSED_DIR / "gold_all.parquet"
SYMBOLS = ["GOLD", "GOLDM", "GOLDTEN", "GOLDGUINEA", "GOLDPETAL"]
VALUE_TOL = 0.1  # lakhs


@dataclass
class ReconcileResult:
    exit_code: int
    output: str
    calendar: pd.DatetimeIndex | None = None


def load_reference(path: Path) -> pd.DataFrame:
    """Load the report after strict structural and value validation."""
    try:
        tables = pd.read_html(StringIO(path.read_text(encoding="utf-8", errors="replace")))
    except Exception as exc:
        raise paths.DiscoveryError(f"Invalid reference report {path}: cannot parse ({type(exc).__name__}: {exc})") from exc
    required = {"Instrument", "Date", "Commodity", "Traded Contract (Lots)", "Total Value (Lakhs)"}
    table = next((t.copy() for t in tables if required.issubset(t.columns)), None)
    if table is None:
        actual = [list(t.columns) for t in tables]
        raise paths.DiscoveryError(f"Invalid reference report {path}: expected columns {sorted(required)}; found {actual}")
    table = table[(table["Instrument"] == "FUTCOM") & table["Commodity"].isin(SYMBOLS)].copy()
    dates = pd.to_datetime(table["Date"], errors="coerce", dayfirst=True)
    lots = pd.to_numeric(table["Traded Contract (Lots)"].astype(str).str.replace(",", "", regex=False), errors="coerce")
    values = pd.to_numeric(table["Total Value (Lakhs)"].astype(str).str.replace(",", "", regex=False), errors="coerce")
    if dates.isna().any() or lots.isna().any() or values.isna().any():
        raise paths.DiscoveryError(f"Invalid reference report {path}: dates/lots/values contain unparseable values")
    result = pd.DataFrame({"trade_date": dates.dt.normalize(), "symbol": table["Commodity"].astype(str),
                           "ref_lots": lots, "ref_value": values})
    if result.duplicated(["trade_date", "symbol"]).any():
        raise paths.DiscoveryError(f"Invalid reference report {path}: duplicate symbol/date rows")
    return result.sort_values(["trade_date", "symbol"]).reset_index(drop=True)


def compare_details(ref: pd.DataFrame, data: pd.DataFrame):
    """Compare in-coverage symbol-days and identify day-level calendar gaps."""
    ref_days = set(pd.to_datetime(ref.trade_date).dt.normalize())
    data_days = set(pd.to_datetime(data.trade_date).dt.normalize())
    if not ref_days:
        raise ValueError("reference report contains no supported gold futures dates")
    first, last = min(ref_days), max(ref_days)
    # Missing means a reference trading date in the observed data date span without a bhavcopy.
    data_first, data_last = (min(data_days), max(data_days)) if data_days else (None, None)
    missing = sorted(d for d in ref_days if data_first is not None and data_first <= d <= data_last and d not in data_days)
    extra = sorted(d for d in data_days if first <= d <= last and d not in ref_days)
    unreconcilable = sorted(d for d in data_days if d < first or d > last)
    agg = data.groupby(["trade_date", "symbol"], as_index=False).agg(lots=("volume_lots", "sum"), value=("value_lacs", "sum"))
    in_coverage_data = agg[agg.trade_date.isin(ref_days)]
    scoped_ref = ref[(ref.trade_date >= data_first) & (ref.trade_date <= data_last)] if data_first is not None else ref.iloc[0:0]
    merged = scoped_ref.merge(in_coverage_data, on=["trade_date", "symbol"], how="outer", indicator=True)
    compared_day = merged.trade_date.isin(data_days)
    bad = merged[((merged["_merge"] == "both") &
                  ((merged.ref_lots != merged.lots) | ((merged.ref_value - merged.value).abs() > VALUE_TOL))) |
                 ((merged["_merge"] == "left_only") & compared_day) |
                 (merged["_merge"] == "right_only")]
    return bad, missing, extra, unreconcilable, merged


def compare_totals(ref: pd.DataFrame, data: pd.DataFrame):
    """Backward-compatible comparator returning mismatches and day gaps."""
    bad, missing, extra, _, _ = compare_details(ref, data)
    return bad, missing, extra


def reconcile(reference: Path | None = None, data_path: Path = DATA) -> ReconcileResult:
    """Run reconciliation and return a capture-ready report and status."""
    try:
        chosen = paths.discover_reference(reference)
        ref = load_reference(chosen)
        data = pd.read_parquet(data_path)
    except paths.DiscoveryError as exc:
        return ReconcileResult(2, f"RECONCILE: ERROR: {exc}")
    except Exception as exc:
        return ReconcileResult(2, f"RECONCILE: ERROR: could not run ({type(exc).__name__}: {exc})")
    if data.empty or not {"trade_date", "symbol", "volume_lots", "value_lacs"}.issubset(data.columns):
        return ReconcileResult(2, f"RECONCILE: ERROR: invalid or empty dataset: {data_path}")
    try:
        bad, missing, extra, unreconcilable, compared = compare_details(ref, data)
    except Exception as exc:
        return ReconcileResult(2, f"RECONCILE: ERROR: could not compare ({type(exc).__name__}: {exc})")
    ref_days = pd.DatetimeIndex(sorted(ref.trade_date.unique()))
    data_days = pd.DatetimeIndex(sorted(pd.to_datetime(data.trade_date).dt.normalize().unique()))
    calendar = ref_days
    first, last = data_days.min(), data_days.max()
    in_coverage_days = [d for d in data_days if ref_days.min() <= d <= ref_days.max()]
    matched_count = int((compared["_merge"] == "both").sum() - len(bad[bad["_merge"] == "both"]))
    output = [f"Range checked: {first.date()} to {last.date()}",
              f"Trading days expected (from MCX date-wise report within data range): {len([d for d in ref_days if first <= d <= last])} | compared: {len(in_coverage_days)}"]
    if missing:
        output.append("MISSING days (MCX trading day, no bhavcopy): " + str([d.date().isoformat() for d in missing]))
    else:
        output.append("MISSING days: none")
    if extra:
        output.append("UNEXPECTED days (data date absent from MCX calendar): " + str([d.date().isoformat() for d in extra]))
    else:
        output.append("UNEXPECTED days: none")
    if unreconcilable:
        output.append("UNRECONCILABLE (outside reference date coverage; excluded from comparisons): " +
                      str([d.date().isoformat() for d in unreconcilable]))
    else:
        output.append("UNRECONCILABLE days: none")
    output.append(f"\nSymbol-days reconciled: {matched_count} of {len(compared)}")
    if len(bad):
        output.append("MISMATCHES (bhavcopy totals != date-wise report):")
        display = bad.drop(columns=["_merge"]).copy()
        display["trade_date"] = pd.to_datetime(display.trade_date).dt.date
        output.append(display.to_string(index=False))
    else:
        output.append("MISMATCHES: none")
    clean = bool(in_coverage_days) and not (missing or extra or unreconcilable or len(bad))
    code = 0 if clean else 1
    output.append("\nOVERALL: " + ("PASS" if clean else "FAIL"))
    return ReconcileResult(code, "\n".join(output), calendar)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, help="override automatic report discovery")
    parser.add_argument("--data", type=Path, default=DATA, help="built dataset parquet")
    args = parser.parse_args(argv)
    result = reconcile(args.reference, args.data)
    print(result.output)
    return result.exit_code


if __name__ == "__main__":
    sys.exit(main())
