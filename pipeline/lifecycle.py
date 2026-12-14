"""Development-period contract lifecycle panel and summaries."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import paths, pairs, normalize

NORMALIZED = paths.PROCESSED_DIR / "gold_normalized.parquet"
PARQUET = paths.PROCESSED_DIR / "lifecycle.parquet"
SUMMARY_JSON = paths.PROCESSED_DIR / "lifecycle_summary.json"
SUMMARY_TXT = paths.PROCESSED_DIR / "lifecycle_summary.txt"
BUCKETS = ((0, 7, "0-7"), (8, 20, "8-20"), (21, 60, "21-60"), (61, np.inf, "61+"))


def build_lifecycle(normalized: pd.DataFrame, calendar: pd.DatetimeIndex) -> tuple[pd.DataFrame, dict]:
    data = normalized.copy()
    data["trade_date"] = pd.to_datetime(data.trade_date).dt.normalize()
    data["expiry"] = pd.to_datetime(data.expiry).dt.normalize()
    data = data[data.trade_date.le(pd.Timestamp(paths.DEVELOPMENT_END))].copy()
    panel = pairs.build_panel(data, calendar)
    cal = pd.DatetimeIndex(calendar).normalize().unique().sort_values()
    positions = {d: i for i, d in enumerate(cal)}
    panel["sessions_to_expiry"] = [
        int(max(0, cal.searchsorted(pd.Timestamp(e), side="right") - positions[pd.Timestamp(d)] - 1))
        if pd.Timestamp(d) in positions else np.nan for d, e in zip(panel.trade_date, panel.expiry)]
    contracts = normalize.load_contracts(paths.ROOT / "config" / "contracts.yaml")
    panel["ghost"] = ~panel.traded.astype(bool)
    panel["grams_traded"] = [float(r.volume_lots) * contracts[str(r.symbol)].lot_grams for r in panel.itertuples()]
    panel["oi"] = pd.to_numeric(panel.oi_lots, errors="coerce")
    panel = panel.rename(columns={"fine_price_per_gram": "fine_gram_price", "traded": "traded"})
    rows = []
    for (symbol, expiry), group in panel.groupby(["symbol", "expiry"], sort=True):
        traded = group[group.traded.astype(bool)].sort_values("trade_date")
        if traded.empty:
            first = last = peak_date = None
            count = 0
        else:
            first, last = traded.trade_date.iloc[0], traded.trade_date.iloc[-1]
            count = len(traded)
            peak_date = traded.loc[traded.oi.idxmax(), "trade_date"] if traded.oi.notna().any() else None
        medians = {}
        for low, high, label in BUCKETS:
            mask = traded.days_to_expiry.between(low, high)
            vals = traded.loc[mask, "grams_traded"]
            medians[label] = float(vals.median()) if len(vals) else None
        rows.append({"symbol": str(symbol), "expiry": expiry.date().isoformat(),
                     "first_traded_session": first.date().isoformat() if first is not None else None,
                     "last_traded_session": last.date().isoformat() if last is not None else None,
                     "traded_session_count": count,
                     "peak_oi_date": peak_date.date().isoformat() if peak_date is not None else None,
                     "median_traded_grams_by_days_to_expiry": medians})
    keep = ["trade_date", "symbol", "expiry", "days_to_expiry", "sessions_to_expiry", "in_delivery_window",
            "traded", "ghost", "fine_gram_price", "grams_traded", "oi"]
    panel = panel[keep].sort_values(["symbol", "expiry", "trade_date"]).reset_index(drop=True)
    return panel, {"contracts": rows, "sessions": int(len(panel)), "period_end": paths.DEVELOPMENT_END.isoformat()}


def run_lifecycle(calendar: pd.DatetimeIndex, normalized_path: Path = NORMALIZED):
    normalized = pd.read_parquet(normalized_path)
    frame, summary = build_lifecycle(normalized, calendar)
    PARQUET.parent.mkdir(parents=True, exist_ok=True)
    frame.to_parquet(PARQUET, index=False)
    SUMMARY_JSON.write_text(json.dumps(summary, sort_keys=True, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    lines = ["DEVELOPMENT CONTRACT LIFECYCLE SUMMARY", f"session rows: {len(frame)}"]
    lines.extend(f"{x['symbol']} {x['expiry']}: first={x['first_traded_session']}, last={x['last_traded_session']}, "
                 f"traded_sessions={x['traded_session_count']}, peak_OI={x['peak_oi_date']}, "
                 f"median traded grams by DTE={x['median_traded_grams_by_days_to_expiry']}" for x in summary["contracts"])
    SUMMARY_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Saved lifecycle panel ({len(frame)} development rows) -> {PARQUET}")
    return frame, summary


if __name__ == "__main__":
    ref = paths.discover_reference()
    run_lifecycle(pairs.load_trading_calendar(ref))
