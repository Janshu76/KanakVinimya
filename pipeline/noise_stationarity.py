"""Stage 4c noise and stationarity diagnostics (research only)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller

from . import paths

PAIRS = paths.PROCESSED_DIR / "pairs.parquet"
SIGNALS = paths.PROCESSED_DIR / "signals.parquet"
OUTPUT = paths.PROCESSED_DIR / "stage4c_report.txt"
SEAL = pd.Timestamp("2026-11-30")
VIEWS = (("SEPTEMBER", pd.Timestamp("2026-09-01"), pd.Timestamp("2026-09-30")),
         ("OCTOBER-NOVEMBER", pd.Timestamp("2026-10-01"), SEAL),
         ("COMBINED", pd.Timestamp("2026-09-01"), SEAL))
PAIR_SYMBOLS = {"GOLDPETAL/GOLDTEN": ("GOLDPETAL", "GOLDTEN"),
                "GOLDGUINEA/GOLDTEN": ("GOLDGUINEA", "GOLDTEN")}


def lag1_change_autocorrelation(values) -> float:
    """Lag-one correlation of daily first differences."""
    changes = pd.Series(values, dtype=float).diff().dropna()
    return float(changes.autocorr(1)) if len(changes) >= 3 else float("nan")


def ar1_coefficient(values) -> float:
    x = np.asarray(values, dtype=float)
    if len(x) < 3 or not np.isfinite(x).all():
        return float("nan")
    prior, current = x[:-1], x[1:]
    design = np.column_stack((np.ones(len(prior)), prior))
    return float(np.linalg.lstsq(design, current, rcond=None)[0][1])


def trimmed_mean(values, proportion: float = .10) -> float:
    x = np.sort(np.asarray(values, dtype=float))
    x = x[np.isfinite(x)]
    cut = int(math.floor(len(x) * proportion))
    return float(np.mean(x[cut:len(x)-cut])) if len(x) and len(x)-2*cut > 0 else float("nan")


def winsorized_mean(values, lower: float = .05, upper: float = .95) -> float:
    x = np.asarray(values, dtype=float)
    x = x[np.isfinite(x)]
    if not len(x):
        return float("nan")
    lo, hi = np.quantile(x, [lower, upper])
    return float(np.mean(np.clip(x, lo, hi)))


def _fmt(x) -> str:
    return "NA" if x is None or not np.isfinite(float(x)) else f"{float(x):.6f}"


def _prepared_pairs(pair_frame: pd.DataFrame) -> pd.DataFrame:
    """Select observed same-expiry pair rows and derive traded grams from source lots."""
    required = {"trade_date", "symbol_a", "symbol_b", "expiry_a", "expiry_b", "relative_spread",
                "volume_lots_a", "volume_lots_b", "in_delivery_window"}
    missing = required - set(pair_frame.columns)
    if missing:
        raise ValueError(f"pairs input missing columns: {', '.join(sorted(missing))}")
    contracts = __import__("yaml").safe_load((paths.ROOT / "config" / "contracts.yaml").read_text(encoding="utf-8"))["contracts"]
    data = pair_frame.copy()
    data["trade_date"] = pd.to_datetime(data.trade_date).dt.normalize()
    data["expiry_a"] = pd.to_datetime(data.expiry_a).dt.normalize()
    data["expiry_b"] = pd.to_datetime(data.expiry_b).dt.normalize()
    data = data.loc[data.trade_date.between("2026-09-01", SEAL) & data.expiry_a.eq(data.expiry_b)].copy()
    data["pair"] = data.symbol_a.astype(str) + "/" + data.symbol_b.astype(str)
    data = data.loc[data.pair.isin(PAIR_SYMBOLS)].copy()
    data["expiry"] = data.expiry_a
    data["R"] = pd.to_numeric(data.relative_spread, errors="coerce")
    data["traded_grams_a"] = data.volume_lots_a.astype(float) * data.symbol_a.map({k: v["lot_grams"] for k, v in contracts.items()})
    data["traded_grams_b"] = data.volume_lots_b.astype(float) * data.symbol_b.map({k: v["lot_grams"] for k, v in contracts.items()})
    data["eligible"] = (np.isfinite(data.R) & data.volume_lots_a.gt(0) & data.volume_lots_b.gt(0) &
                        ~data.in_delivery_window.astype(bool) & data.traded_grams_a.ge(100) & data.traded_grams_b.ge(100))
    data["thin_grams"] = data[["traded_grams_a", "traded_grams_b"]].min(axis=1)
    return data.sort_values(["pair", "expiry", "trade_date"]).reset_index(drop=True)


def _segments(group: pd.DataFrame, dates: pd.DatetimeIndex) -> list[pd.DataFrame]:
    valid = group.loc[group.eligible].sort_values("trade_date").copy()
    if valid.empty:
        return []
    pos = {d: i for i, d in enumerate(dates)}
    breaks = valid.trade_date.map(pos).diff().ne(1).cumsum()
    return [piece for _, piece in valid.groupby(breaks)]


def build_noise_report(pair_frame: pd.DataFrame) -> str:
    data = _prepared_pairs(pair_frame)
    expiry_labels = {pair: {expiry: f"E{i:02d}" for i, expiry in enumerate(
        sorted(data.loc[data.pair.eq(pair), "expiry"].unique()), 1)} for pair in PAIR_SYMBOLS}
    lines = ["STAGE 4c — NOISE AND STATIONARITY (research-only)",
             "R comes from pairs data. Rows after 2026-11-30 are sealed and excluded.",
             "Eligibility excludes delivery-window rows, ghost/non-trading legs, and rows below 100 traded grams on either leg.",
             "ADF has low power at this n; results are counts and diagnostics only, not proof."]
    for view, start, end in VIEWS:
        part = data.loc[data.trade_date.between(start, end)].copy()
        calendar = pd.DatetimeIndex(sorted(part.trade_date.unique()))
        lines.extend(["", f"VIEW: {view}", "Noise: series need >=15 consecutive-session eligible observations.",
                      "pair | qualifying series | mean lag1 autocorr(dR) | median lag1 autocorr(dR)"])
        for pair in PAIR_SYMBOLS:
            acfs = []
            groups = part.loc[part.pair.eq(pair)].groupby("expiry", sort=True)
            for _, group in groups:
                for segment in _segments(group, calendar):
                    if len(segment) >= 15:
                        acf = lag1_change_autocorrelation(segment.R)
                        if np.isfinite(acf):
                            acfs.append(acf)
            lines.append(f"{pair} | {len(acfs)} | {_fmt(np.mean(acfs) if acfs else np.nan)} | {_fmt(np.median(acfs) if acfs else np.nan)}")
        lines.extend(["Noise by thinner-leg traded-grams tercile (pooled within pair):",
                      "pair | tercile | observations | lag1 autocorrelation(dR)"])
        for pair in PAIR_SYMBOLS:
            g = part.loc[part.pair.eq(pair) & part.eligible].copy()
            if len(g):
                try:
                    g["tercile"] = pd.qcut(g.thin_grams, 3, labels=["low", "middle", "high"], duplicates="drop")
                except ValueError:
                    g["tercile"] = pd.Series(pd.NA, index=g.index, dtype="string")
            else:
                g["tercile"] = pd.Series(dtype="string")
            for tier in ("low", "middle", "high"):
                # Pool adjacent differences only when both dates are in this tercile and adjacent sessions.
                prev, cur = [], []
                for _, group in g.groupby("expiry", sort=True):
                    segs = _segments(group, calendar)
                    for seg in segs:
                        tier_rows = seg.assign(delta=seg.R.diff())
                        # qcut labels are carried by the original row index.
                        tier_rows["tier"] = g.loc[tier_rows.index, "tercile"].astype("string").to_numpy()
                        vals = tier_rows.delta.to_numpy(dtype=float)
                        labels = tier_rows.tier.to_numpy(dtype=str)
                        for i in range(1, len(vals)):
                            if labels[i] == tier and labels[i-1] == tier and np.isfinite(vals[i-1:i+1]).all():
                                prev.append(vals[i-1]); cur.append(vals[i])
                acf = np.corrcoef(prev, cur)[0, 1] if len(prev) >= 2 and np.std(prev) and np.std(cur) else np.nan
                lines.append(f"{pair} | {tier} | {len(cur)} | {_fmt(acf)}")
        lines.extend(["Stationarity, per eligible series with >=30 consecutive-session observations:",
                      "pair | expiry | n | ADF p-value (constant, autolag=AIC) | AR(1) phi | half-life"])
        total = 0
        for pair in PAIR_SYMBOLS:
            for expiry, group in part.loc[part.pair.eq(pair)].groupby("expiry", sort=True):
                for segment in _segments(group, calendar):
                    if len(segment) < 30:
                        continue
                    x = segment.R.to_numpy(dtype=float)
                    try:
                        pvalue = float(adfuller(x, regression="c", autolag="AIC", result_object=False)[1])
                    except Exception:
                        pvalue = np.nan
                    phi = ar1_coefficient(x)
                    half = math.log(.5) / math.log(phi) if 0 < phi < 1 else np.nan
                    lines.append(f"{pair} | {expiry_labels[pair][expiry]} | {len(x)} | {_fmt(pvalue)} | {_fmt(phi)} | {_fmt(half)}")
                    total += 1
        lines.append(f"Qualifying stationarity series: {total}")
    return "\n".join(lines)


def build_report(pair_frame: pd.DataFrame, signals_frame: pd.DataFrame) -> str:
    from .cross_expiry import build_cross_expiry_report, build_residual_signals
    noise = build_noise_report(pair_frame)
    residual = build_residual_signals(pair_frame)
    cross = build_cross_expiry_report(residual, signals_frame)
    return noise + "\n\n" + cross + "\n"


def run_stage4c(pair_path: Path = PAIRS, signals_path: Path = SIGNALS,
                output_path: Path = OUTPUT) -> tuple[int, str]:
    try:
        pair_frame = pd.read_parquet(pair_path)
        signals_frame = pd.read_parquet(signals_path)
        report = build_report(pair_frame, signals_frame)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(report, encoding="utf-8")
        print(report)
        print(f"Saved research-only Stage 4c report -> {output_path}")
        return 0, f"report written: {output_path}"
    except (OSError, ValueError, KeyError, TypeError) as exc:
        msg = f"Stage 4c failed: {exc}"
        print(msg)
        return 1, msg


def main() -> int:
    code, _ = run_stage4c()
    return code


if __name__ == "__main__":
    sys.exit(main())
