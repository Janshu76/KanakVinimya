"""Create contract panels and descriptive, same-expiry relative-value pairs."""
from __future__ import annotations

import sys
import argparse
from io import StringIO
from itertools import combinations
from pathlib import Path

import pandas as pd
from . import paths


PANEL_KEYS = ["trade_date", "symbol", "expiry"]
REFERENCE_CALENDAR = paths.REFERENCE_DIR / "DateWise_2026-12-8_Detail_report.xls"


def load_trading_calendar(path: Path) -> pd.DatetimeIndex:
    """Read distinct trading dates from the MCX date-wise HTML report."""
    if not path.is_file():
        raise FileNotFoundError(f"MCX trading calendar report not found: {path}")
    tables = pd.read_html(StringIO(path.read_text(encoding="utf-8", errors="replace")))
    table = next((item for item in tables if "Date" in item.columns), None)
    if table is None:
        raise ValueError(f"{path}: expected a date-wise report with a Date column")
    dates = pd.to_datetime(table["Date"], errors="coerce", dayfirst=True)
    if dates.isna().any():
        raise ValueError(f"{path}: one or more report dates could not be parsed")
    return pd.DatetimeIndex(dates.dt.normalize().drop_duplicates().sort_values())


def build_panel(df: pd.DataFrame, trading_calendar: pd.DatetimeIndex | None = None) -> pd.DataFrame:
    """Add calendar-based days-to-expiry and last-three-session delivery flags.

    When no report calendar is supplied, observed dates in the input parquet are
    used. Expiries beyond the calendar coverage are left unflagged because their
    last three sessions cannot be known from an incomplete calendar.
    """
    required = set(PANEL_KEYS + ["traded", "fine_price_per_gram", "volume_lots", "oi_lots"])
    missing = sorted(required - set(df.columns))
    if missing:
        raise ValueError(f"normalized input missing columns: {', '.join(missing)}")
    panel = df[list(required)].copy()
    panel["trade_date"] = pd.to_datetime(panel.trade_date).dt.normalize()
    panel["expiry"] = pd.to_datetime(panel.expiry).dt.normalize()
    dup = panel.duplicated(PANEL_KEYS)
    if dup.any():
        raise ValueError(f"duplicate contract-day rows: {int(dup.sum())}")
    panel["days_to_expiry"] = (panel.expiry - panel.trade_date).dt.days
    calendar = pd.DatetimeIndex(pd.to_datetime(trading_calendar if trading_calendar is not None
                                               else panel.trade_date.unique())).normalize().unique().sort_values()
    if calendar.empty:
        raise ValueError("trading calendar is empty")
    absent = sorted(set(panel.trade_date) - set(calendar))
    if absent:
        raise ValueError(f"panel trade dates missing from trading calendar: {[d.date().isoformat() for d in absent]}")
    panel["in_delivery_window"] = False
    calendar_end = calendar.max()
    for expiry in panel.expiry.unique():
        # If the calendar has not reached expiry, don't infer a window from its
        # last observed dates; those sessions may precede the real delivery days.
        if expiry > calendar_end:
            continue
        sessions = calendar[calendar <= expiry]
        delivery_sessions = set(sessions[-3:])
        panel.loc[panel.expiry.eq(expiry), "in_delivery_window"] = panel.loc[
            panel.expiry.eq(expiry), "trade_date"].isin(delivery_sessions)
    # Ghost closes are reference marks only; they cannot enter a price comparison.
    panel.loc[~panel.traded.astype(bool), "fine_price_per_gram"] = float("nan")
    return panel.sort_values(PANEL_KEYS).reset_index(drop=True)


def find_same_expiry_pairs(panel: pd.DataFrame) -> list[tuple[str, str]]:
    """Discover symbol pairs that share at least one expiry in observed data."""
    pairs: set[tuple[str, str]] = set()
    for _, rows in panel.groupby("expiry"):
        symbols = sorted(rows.symbol.unique())
        pairs.update(combinations(symbols, 2))
    return sorted(pairs)


def make_pairs(panel: pd.DataFrame, cross_family: bool = False) -> pd.DataFrame:
    """Compute spreads only when both legs traded; cross-family is opt-in."""
    columns = ["trade_date", "symbol_a", "symbol_b", "expiry_a", "expiry_b", "price_a", "price_b",
               "spread", "relative_spread", "volume_lots_a", "volume_lots_b", "oi_lots_a", "oi_lots_b",
               "days_to_expiry_a", "days_to_expiry_b", "in_delivery_window_a", "in_delivery_window_b",
               "in_delivery_window", "cross_family", "expiry_gap_days"]
    records: list[dict] = []
    active = panel[panel.traded.astype(bool) & panel.fine_price_per_gram.notna()]
    for date, group in active.groupby("trade_date", sort=True):
        rows = list(group.to_dict("records"))
        for left, right in combinations(rows, 2):
            same = left["expiry"] == right["expiry"]
            if not same and not cross_family:
                continue
            a, b = sorted((left, right), key=lambda x: x["symbol"])
            pa, pb = float(a["fine_price_per_gram"]), float(b["fine_price_per_gram"])
            if pb == 0:
                raise ValueError(f"zero normalized price for {b['symbol']} on {date}")
            records.append({"trade_date": date, "symbol_a": a["symbol"], "symbol_b": b["symbol"],
                            "expiry_a": a["expiry"], "expiry_b": b["expiry"], "price_a": pa, "price_b": pb,
                            "spread": pa-pb, "relative_spread": (pa-pb)/pb,
                            "volume_lots_a": a["volume_lots"], "volume_lots_b": b["volume_lots"],
                            "oi_lots_a": a["oi_lots"], "oi_lots_b": b["oi_lots"],
                            "days_to_expiry_a": a["days_to_expiry"], "days_to_expiry_b": b["days_to_expiry"],
                            "in_delivery_window_a": bool(a["in_delivery_window"]),
                            "in_delivery_window_b": bool(b["in_delivery_window"]),
                            # A pair is flagged if either constituent contract is
                            # in delivery, so analyses can exclude delivery risk.
                            "in_delivery_window": bool(a["in_delivery_window"] or b["in_delivery_window"]),
                            "cross_family": not same, "expiry_gap_days": abs((a["expiry"]-b["expiry"]).days)})
    return pd.DataFrame.from_records(records, columns=columns)


def report(pairs: pd.DataFrame) -> None:
    """Print descriptive relative-spread statistics and expiry-stage samples."""
    if pairs.empty:
        print("No eligible traded contract pairs.")
        return
    for (a, b), group in pairs.groupby(["symbol_a", "symbol_b"], sort=True):
        r_pct = 100 * group.relative_spread
        print(f"{a}/{b}: n={len(r_pct)} R_pct mean={r_pct.mean():.6f}% std={r_pct.std():.6f}% "
              f"min={r_pct.min():.6f}% max={r_pct.max():.6f}%")
        bins = pd.cut(group.days_to_expiry_a, bins=[-1, 7, 30, 90, float("inf")],
                      labels=["0-7", "8-30", "31-90", "90+"])
        bucket = group.assign(expiry_bucket=bins, R_pct=r_pct).groupby("expiry_bucket", observed=True).R_pct.agg(
            ["count", "mean", "std"])
        bucket = bucket.rename(columns={"mean": "mean_pct", "std": "std_pct"})
        print("days_to_expiry bucket: n, mean_R_pct, std_R_pct")
        print(bucket.to_string())


def run_pairs(input_path: Path, output_path: Path, calendar: pd.DatetimeIndex | None,
              cross_family: bool = False) -> int:
    try:
        raw = pd.read_parquet(input_path)
        panel = build_panel(raw, calendar)
        pairs = make_pairs(panel, cross_family=cross_family)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        pairs.to_parquet(output_path, index=False)
        report(pairs.loc[~pairs.in_delivery_window])
        print(f"Saved {len(pairs)} pair observations -> {output_path}")
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f"Pair analysis failed: {exc}")
        return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--calendar", type=Path,
                        help="MCX date-wise report used to identify trading sessions")
    parser.add_argument("--cross-family", action="store_true")
    args = parser.parse_args()
    if args.calendar is not None:
        calendar = load_trading_calendar(args.calendar)
    else:
        try:
            chosen = paths.discover_reference()
            calendar = load_trading_calendar(chosen)
        except paths.DiscoveryError as exc:
            if str(exc).startswith("No DateWise"):
                print(f"[WARN] {exc}. Delivery-window flags use observed bhavcopy dates because the MCX trading calendar is unavailable.")
                calendar = None
            else:
                print(f"Pair analysis failed: {exc}")
                return 2
    return run_pairs(args.input, args.output, calendar, args.cross_family)


if __name__ == "__main__":
    sys.exit(main())
