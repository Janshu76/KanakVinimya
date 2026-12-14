"""Stage 3 descriptive, no-look-ahead baseline signals for fixed contract pairs."""
from __future__ import annotations

import argparse
import hashlib
import math
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from . import paths
from .normalize import load_contracts
from .pairs import build_panel, load_trading_calendar

CONFIG = paths.ROOT / "config" / "stage3.yaml"
CONTRACT_CONFIG = paths.ROOT / "config" / "contracts.yaml"
NORMALIZED = paths.PROCESSED_DIR / "gold_normalized.parquet"
PAIRS = paths.PROCESSED_DIR / "pairs.parquet"
OUTPUT = paths.PROCESSED_DIR / "signals.parquet"
REPORT = paths.PROCESSED_DIR / "stage3_report.txt"
FINAL_TEST_MARKER = paths.PROCESSED_DIR / "final_test_done.txt"
STATUSES = ("ok", "delivery_window", "thin_leg", "insufficient_history", "zero_std", "ghost_leg")
OUTPUT_COLUMNS = (
    "trade_date", "pair", "expiry", "days_to_expiry", "R", "rolling_mean", "rolling_std",
    "n_history", "z", "flag", "status", "volume_lots_a", "volume_lots_b",
    "traded_grams_a", "traded_grams_b", "oi_lots_a", "oi_lots_b",
    "eval_dR_1", "eval_dR_3", "eval_dR_5",
)


class Stage3Error(ValueError):
    """Invalid Stage 3 inputs or unsafe final-test request."""


@dataclass(frozen=True)
class Stage3Config:
    pairs: tuple[tuple[str, str, str], ...]
    window: int
    min_history: int
    z_threshold: float
    min_traded_grams: float
    evaluation_horizons: tuple[int, ...]
    sealed_start: pd.Timestamp
    sealed_end: pd.Timestamp
    development_start: pd.Timestamp
    development_end: pd.Timestamp


def load_stage3_config(path: Path = CONFIG) -> Stage3Config:
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise Stage3Error(f"cannot load Stage 3 config {path}: {exc}") from exc
    try:
        pair_specs = tuple((str(p["name"]), str(p["symbol_a"]), str(p["symbol_b"])) for p in raw["pairs"])
        window, min_history = int(raw["window"]), int(raw["min_history"])
        threshold, min_grams = float(raw["z_threshold"]), float(raw["min_traded_grams"])
        horizons = tuple(int(x) for x in raw["evaluation_horizons"])
        sealed = raw["sealed_period"]
        development = raw["development_period"]
        dates = tuple(pd.Timestamp(x).normalize() for x in
                      (sealed["start"], sealed["end"], development["start"], development["end"]))
    except (KeyError, TypeError, ValueError) as exc:
        raise Stage3Error(f"malformed Stage 3 config {path}: {exc}") from exc
    if not pair_specs or any(name != f"{a}/{b}" or not a or not b for name, a, b in pair_specs):
        raise Stage3Error("each configured pair must have name exactly SYMBOL_A/SYMBOL_B")
    if window < 1 or min_history < 2 or min_history > window:
        raise Stage3Error("window must be positive and min_history must be between 2 and window")
    if threshold <= 0 or min_grams < 0 or not math.isfinite(threshold + min_grams):
        raise Stage3Error("z_threshold must be positive and min_traded_grams must be finite and nonnegative")
    if horizons != (1, 3, 5):
        raise Stage3Error("evaluation_horizons must be [1, 3, 5]")
    if dates[0] > dates[1] or dates[2] > dates[3]:
        raise Stage3Error("configured date periods are reversed")
    return Stage3Config(pair_specs, window, min_history, threshold, min_grams, horizons,
                        dates[0], dates[1], dates[2], dates[3])


def _normalized_dates(df: pd.DataFrame, column: str) -> pd.Series:
    return pd.to_datetime(df[column]).dt.normalize()


def prepare_pair_observations(normalized: pd.DataFrame, pair_data: pd.DataFrame,
                              calendar: pd.DatetimeIndex, config: Stage3Config,
                              contract_config: Path = CONTRACT_CONFIG) -> pd.DataFrame:
    """Build complete same-expiry daily rows, retaining ghost observations as ineligible rows."""
    required_pair = {"symbol_a", "symbol_b", "expiry_a", "expiry_b", "trade_date", "relative_spread"}
    missing = required_pair - set(pair_data.columns)
    if missing:
        raise Stage3Error(f"pairs input missing columns: {', '.join(sorted(missing))}")
    contracts = load_contracts(contract_config)
    for _, symbol_a, symbol_b in config.pairs:
        if symbol_a not in contracts or symbol_b not in contracts:
            raise Stage3Error(f"missing verified lot-size facts for {symbol_a}/{symbol_b}")
        for symbol in (symbol_a, symbol_b):
            if not contracts[symbol].verified:
                raise Stage3Error(f"{symbol}: verified contract facts are required")

    panel = build_panel(normalized, calendar)
    pair_rows = pair_data.copy()
    pair_rows["trade_date"] = _normalized_dates(pair_rows, "trade_date")
    pair_rows["expiry_a"] = _normalized_dates(pair_rows, "expiry_a")
    pair_rows["expiry_b"] = _normalized_dates(pair_rows, "expiry_b")
    pair_rows["pair"] = pair_rows.symbol_a.astype(str) + "/" + pair_rows.symbol_b.astype(str)
    requested = {name for name, _, _ in config.pairs}
    pair_rows = pair_rows[pair_rows.pair.isin(requested)].copy()
    if "cross_family" in pair_rows and pair_rows.cross_family.astype(bool).any():
        raise Stage3Error("Stage 3 input contains cross-family pairs; only same-expiry pairs are supported")
    if not pair_rows.expiry_a.eq(pair_rows.expiry_b).all():
        raise Stage3Error("Stage 3 requires matching expiries for both pair legs")
    pair_rows["expiry"] = pair_rows.expiry_a
    key = ["trade_date", "pair", "expiry"]
    if pair_rows.duplicated(key).any():
        raise Stage3Error("duplicate Stage 2 pair observations")
    pair_values = pair_rows.set_index(key).relative_spread

    records: list[dict] = []
    found_series: set[str] = set()
    for pair_name, symbol_a, symbol_b in config.pairs:
        expiries = sorted(pair_rows.loc[pair_rows.pair.eq(pair_name), "expiry"].unique())
        if not expiries:
            raise Stage3Error(f"configured pair {pair_name} has no same-expiry Stage 2 observations")
        a_panel = panel[panel.symbol.eq(symbol_a)].copy()
        b_panel = panel[panel.symbol.eq(symbol_b)].copy()
        cols = ["trade_date", "expiry", "traded", "fine_price_per_gram", "volume_lots", "oi_lots", "in_delivery_window"]
        a_panel = a_panel[cols].rename(columns={c: f"{c}_a" for c in cols if c not in ("trade_date", "expiry")})
        b_panel = b_panel[cols].rename(columns={c: f"{c}_b" for c in cols if c not in ("trade_date", "expiry")})
        joined = a_panel.merge(b_panel, on=["trade_date", "expiry"], how="inner", validate="one_to_one")
        joined = joined[joined.expiry.isin(expiries)].copy()
        for row in joined.itertuples(index=False):
            trade_date = pd.Timestamp(row.trade_date).normalize()
            expiry = pd.Timestamp(row.expiry).normalize()
            both_traded = bool(row.traded_a) and bool(row.traded_b)
            r_value = float("nan")
            obs_key = (trade_date, pair_name, expiry)
            if both_traded:
                if obs_key not in pair_values.index:
                    raise Stage3Error(f"traded pair missing from Stage 2 output: {pair_name} {trade_date.date()} {expiry.date()}")
                r_value = float(pair_values.loc[obs_key])
                if not math.isfinite(r_value):
                    raise Stage3Error(f"non-finite Stage 2 R for {pair_name} on {trade_date.date()}")
            grams_a = float(row.volume_lots_a) * float(contracts[symbol_a].lot_grams)
            grams_b = float(row.volume_lots_b) * float(contracts[symbol_b].lot_grams)
            records.append({
                "trade_date": trade_date, "pair": pair_name, "expiry": expiry,
                "days_to_expiry": int((expiry - trade_date).days), "R": r_value,
                "in_delivery_window": bool(row.in_delivery_window_a or row.in_delivery_window_b),
                "traded_a": bool(row.traded_a), "traded_b": bool(row.traded_b),
                "volume_lots_a": float(row.volume_lots_a), "volume_lots_b": float(row.volume_lots_b),
                "traded_grams_a": grams_a, "traded_grams_b": grams_b,
                "oi_lots_a": float(row.oi_lots_a), "oi_lots_b": float(row.oi_lots_b),
            })
            found_series.add(pair_name)
    missing_pairs = requested - found_series
    if missing_pairs:
        raise Stage3Error(f"no normalized same-expiry rows found for pair(s): {', '.join(sorted(missing_pairs))}")
    observations = pd.DataFrame.from_records(records)
    if observations.empty:
        raise Stage3Error("no pair observations were generated")
    if observations.duplicated(["trade_date", "pair", "expiry"]).any():
        raise Stage3Error("duplicate prepared pair/expiry/date observations")
    return observations.sort_values(["pair", "expiry", "trade_date"]).reset_index(drop=True)


def compute_signals(observations: pd.DataFrame, window: int = 20, min_history: int = 10,
                    z_threshold: float = 2.0, min_traded_grams: float = 100.0) -> pd.DataFrame:
    """Compute strictly backward-looking signals; evaluation columns are never inputs."""
    needed = {"trade_date", "pair", "expiry", "days_to_expiry", "R", "in_delivery_window",
              "traded_a", "traded_b", "traded_grams_a", "traded_grams_b",
              "volume_lots_a", "volume_lots_b", "oi_lots_a", "oi_lots_b"}
    missing = needed - set(observations.columns)
    if missing:
        raise Stage3Error(f"observations missing columns: {', '.join(sorted(missing))}")
    if window < 1 or min_history < 2 or min_history > window:
        raise Stage3Error("invalid rolling window/min_history")
    # Explicit projection ensures any eval_* columns supplied by callers cannot influence signal fields.
    out = observations[list(needed)].copy()
    out["trade_date"] = _normalized_dates(out, "trade_date")
    out["expiry"] = _normalized_dates(out, "expiry")
    series_key = ["pair", "expiry", "trade_date"]
    if out.duplicated(series_key).any():
        raise Stage3Error("duplicate observations within a pair/expiry/date series")
    out["rolling_mean"] = float("nan")
    out["rolling_std"] = float("nan")
    out["n_history"] = 0
    out["z"] = float("nan")
    out["flag"] = float("nan")
    out["status"] = ""

    for (_, _), indices in out.groupby(["pair", "expiry"], sort=False).groups.items():
        ordered_indices = list(out.loc[indices].sort_values("trade_date").index)
        history: list[float] = []
        for idx in ordered_indices:
            row = out.loc[idx]
            prior = history[-window:]
            out.at[idx, "n_history"] = len(prior)
            if bool(row.in_delivery_window):
                out.at[idx, "status"] = "delivery_window"
                continue
            if not bool(row.traded_a) or not bool(row.traded_b) or not math.isfinite(float(row.R)):
                out.at[idx, "status"] = "ghost_leg"
                continue
            if float(row.traded_grams_a) < min_traded_grams or float(row.traded_grams_b) < min_traded_grams:
                out.at[idx, "status"] = "thin_leg"
                continue
            if not prior:
                mean, std = float("nan"), float("nan")
            else:
                mean = float(np.mean(prior))
                std = float(np.std(prior, ddof=1)) if len(prior) > 1 else float("nan")
            out.at[idx, "rolling_mean"] = mean
            out.at[idx, "rolling_std"] = std
            if len(prior) < min_history:
                out.at[idx, "status"] = "insufficient_history"
            elif not math.isfinite(std) or std == 0:
                out.at[idx, "status"] = "zero_std"
            else:
                z = (float(row.R) - mean) / std
                out.at[idx, "z"] = z
                out.at[idx, "flag"] = 1 if z >= z_threshold else (-1 if z <= -z_threshold else 0)
                out.at[idx, "status"] = "ok"
            # The current eligible R enters history only after its own signal is computed.
            history.append(float(row.R))

    out["n_history"] = out.n_history.astype("int64")
    return out


def add_evaluations(signals: pd.DataFrame, calendar: pd.DatetimeIndex,
                    sealed_start: pd.Timestamp, sealed_end: pd.Timestamp,
                    final_test: bool = False, horizons: tuple[int, ...] = (1, 3, 5),
                    evaluation_end: pd.Timestamp | None = None) -> pd.DataFrame:
    """Add descriptive future changes after signals have been fixed."""
    out = signals.copy()
    for h in horizons:
        out[f"eval_dR_{h}"] = float("nan")
    cal = pd.DatetimeIndex(pd.to_datetime(calendar)).normalize().unique().sort_values()
    cal_pos = {date: pos for pos, date in enumerate(cal)}
    missing = sorted(set(out.trade_date) - set(cal))
    if missing:
        raise Stage3Error(f"signal dates absent from trading calendar: {[d.date().isoformat() for d in missing]}")
    row_lookup: dict[tuple[str, pd.Timestamp, pd.Timestamp], int] = {}
    for idx, row in out.iterrows():
        row_lookup[(str(row.pair), pd.Timestamp(row.expiry), pd.Timestamp(row.trade_date))] = idx
    for idx, row in out.iterrows():
        trade_date = pd.Timestamp(row.trade_date)
        if row.status != "ok" or not math.isfinite(float(row.R)):
            continue
        if not final_test and sealed_start <= trade_date <= sealed_end:
            continue
        pos = cal_pos[trade_date]
        for h in horizons:
            target_pos = pos + h
            if target_pos >= len(cal):
                continue
            target_date = cal[target_pos]
            if evaluation_end is not None and target_date > evaluation_end:
                continue
            target_idx = row_lookup.get((str(row.pair), pd.Timestamp(row.expiry), target_date))
            if target_idx is None:
                continue
            target = out.loc[target_idx]
            if target.status in ("delivery_window", "ghost_leg") or not math.isfinite(float(target.R)):
                continue
            out.at[idx, f"eval_dR_{h}"] = float(target.R) - float(row.R)
    return out


def _period_rows(signals: pd.DataFrame, start: pd.Timestamp, end: pd.Timestamp) -> pd.DataFrame:
    return signals[signals.trade_date.between(start, end)].copy()


def flagged_episodes(rows: pd.DataFrame, calendar: pd.DatetimeIndex) -> list[pd.DataFrame]:
    """Return same-sign flags on adjacent calendar sessions, grouped by pair/expiry.

    This is the Stage 3 episode definition. Stage 4 diagnostics reuse these exact
    episode boundaries so episode counts cannot drift between stages.
    """
    session_pos = {pd.Timestamp(d): i for i, d in enumerate(calendar)}
    episodes: list[pd.DataFrame] = []
    for _, series in rows.groupby(["pair", "expiry"], sort=False):
        flagged = series[series.flag.isin([1, -1])].sort_values("trade_date")
        current: list[int] = []
        prev_flag = prev_pos = None
        for idx, row in flagged.iterrows():
            pos = session_pos[pd.Timestamp(row.trade_date)]
            if current and (row.flag != prev_flag or pos != prev_pos + 1):
                episodes.append(series.loc[current].sort_values("trade_date"))
                current = []
            current.append(idx)
            prev_flag, prev_pos = row.flag, pos
        if current:
            episodes.append(series.loc[current].sort_values("trade_date"))
    return episodes


def _episode_counts(rows: pd.DataFrame, calendar: pd.DatetimeIndex) -> tuple[int, int, int]:
    episodes = flagged_episodes(rows, calendar)
    total = len(episodes)
    plus = sum(int(episode.flag.iloc[0] == 1) for episode in episodes)
    minus = sum(int(episode.flag.iloc[0] == -1) for episode in episodes)
    return total, plus, minus


def _fmt_num(value) -> str:
    return "NA" if pd.isna(value) else f"{float(value):.6f}"


def _build_report(signals: pd.DataFrame, config: Stage3Config, calendar: pd.DatetimeIndex,
                  start: pd.Timestamp, end: pd.Timestamp, title: str,
                  include_sensitivity: bool = True,
                  sensitivity_observations: pd.DataFrame | None = None) -> str:
    period = _period_rows(signals, start, end)
    lines = [title, f"Date range: {start.date()} to {end.date()}",
             "R = (fine-gram price A - fine-gram price B) / fine-gram price B.",
             f"Fixed parameters: window={config.window}, min_history={config.min_history}, "
             f"z_threshold={config.z_threshold:g}, min_traded_grams={config.min_traded_grams:g}.",
             "Only eligible observations enter history; each series is one pair and expiry.",
             "Consecutive days are strongly dependent, so n overstates the amount of independent evidence."]
    for pair_name, _, _ in config.pairs:
        group = period[period.pair.eq(pair_name)].copy()
        lines.extend(["", f"PAIR: {pair_name}", "Observation counts by status (excluded rows and reasons):"])
        counts = group.status.value_counts()
        excluded = 0
        for status in STATUSES:
            n = int(counts.get(status, 0))
            if status != "ok":
                excluded += n
            lines.append(f"  {status}: {n}")
        lines.append(f"  excluded total: {excluded}")
        finite_z = group.loc[np.isfinite(group.z), "z"]
        if len(finite_z):
            share = float((finite_z.abs() >= 2).mean())
            lines.append("z distribution: count={:d}, mean={}, std={}, min={}, max={}, share(|z|>=2)={:.6f} ({:d}/{:d})".format(
                len(finite_z), _fmt_num(finite_z.mean()), _fmt_num(finite_z.std(ddof=1)),
                _fmt_num(finite_z.min()), _fmt_num(finite_z.max()), share,
                int((finite_z.abs() >= 2).sum()), len(finite_z)))
        else:
            lines.append("z distribution: count=0, mean=NA, std=NA, min=NA, max=NA, share(|z|>=2)=NA")
        plus = int(group.flag.eq(1).sum())
        minus = int(group.flag.eq(-1).sum())
        n_expiries = int(group.loc[group.flag.isin([1, -1]), "expiry"].nunique())
        episodes, plus_eps, minus_eps = _episode_counts(group, calendar)
        lines.append(f"flags: +1={plus}, -1={minus}; episodes total={episodes} (+1={plus_eps}, -1={minus_eps}); distinct expiries contributing={n_expiries}")
        lines.append("Mean eval_dR_h by flag (mean; n):")
        for flag, label in ((1, "+1"), (-1, "-1"), (0, "0 (unflagged)")):
            flagged = group[group.flag.eq(flag)]
            parts = []
            for h in config.evaluation_horizons:
                vals = flagged[f"eval_dR_{h}"].dropna()
                parts.append(f"h={h}: {_fmt_num(vals.mean())}; n={len(vals)}")
            lines.append(f"  flag {label}: " + " | ".join(parts))

    if include_sensitivity:
        # Sensitivity uses only the specified alternatives; registered defaults remain unchanged.
        source = sensitivity_observations
        if source is not None:
            lines.extend(["", "SENSITIVITY TABLE — min_traded_grams (alternatives only; defaults unchanged)"])
            lines.append("pair | min_traded_grams | eligible | finite_z | flags_+1 | flags_-1")
            for pair_name, _, _ in config.pairs:
                for min_grams in (10.0, 100.0, 1000.0):
                    variant = compute_signals(source, config.window, config.min_history,
                                              config.z_threshold, min_grams)
                    v = _period_rows(variant[variant.pair.eq(pair_name)], config.development_start, config.development_end)
                    eligible = int(v.status.isin(("ok", "insufficient_history", "zero_std")).sum())
                    lines.append(f"{pair_name} | {min_grams:g} | {eligible} | {int(v.z.notna().sum())} | {int(v.flag.eq(1).sum())} | {int(v.flag.eq(-1).sum())}")
            lines.extend(["", "SENSITIVITY TABLE — rolling window (alternatives only; defaults unchanged)"])
            lines.append("pair | window | eligible | finite_z | flags_+1 | flags_-1")
            for pair_name, _, _ in config.pairs:
                for window in (10, 20, 40):
                    min_history = min(config.min_history, window)
                    variant = compute_signals(source, window, min_history,
                                              config.z_threshold, config.min_traded_grams)
                    v = _period_rows(variant[variant.pair.eq(pair_name)], config.development_start, config.development_end)
                    eligible = int(v.status.isin(("ok", "insufficient_history", "zero_std")).sum())
                    lines.append(f"{pair_name} | {window} | {eligible} | {int(v.z.notna().sum())} | {int(v.flag.eq(1).sum())} | {int(v.flag.eq(-1).sum())}")

    if title.lower().startswith("stage 3 baseline signal report"):
        top = period[np.isfinite(period.z)].assign(abs_z=lambda d: d.z.abs()).nlargest(10, "abs_z")
        lines.extend(["", "10 largest |z| observations (development period):",
                      "pair | trade_date | expiry | |z| | R | rolling_mean | rolling_std | days_to_expiry | grams_a | grams_b"])
        for row in top.itertuples(index=False):
            lines.append(f"{row.pair} | {row.trade_date.date()} | {row.expiry.date()} | {_fmt_num(abs(row.z))} | {_fmt_num(row.R)} | {_fmt_num(row.rolling_mean)} | {_fmt_num(row.rolling_std)} | {row.days_to_expiry} | {_fmt_num(row.traded_grams_a)} | {_fmt_num(row.traded_grams_b)}")
    return "\n".join(lines)


def build_report(signals: pd.DataFrame, config: Stage3Config, calendar: pd.DatetimeIndex,
                 final_test: bool = False,
                 sensitivity_observations: pd.DataFrame | None = None) -> str:
    dev = _build_report(signals, config, calendar, config.development_start,
                        config.development_end, "Stage 3 baseline signal report — development period",
                        sensitivity_observations=sensitivity_observations)
    if not final_test:
        return dev
    sealed = _build_report(signals, config, calendar, config.sealed_start, config.sealed_end,
                           "FINAL TEST — sealed period evaluation", include_sensitivity=False,
                           sensitivity_observations=sensitivity_observations)
    return dev + "\n\n" + sealed


def analyze(normalized: pd.DataFrame, pair_data: pd.DataFrame, calendar: pd.DatetimeIndex,
            config: Stage3Config, contract_config: Path = CONTRACT_CONFIG,
            final_test: bool = False) -> pd.DataFrame:
    observations = prepare_pair_observations(normalized, pair_data, calendar, config, contract_config)
    signals = compute_signals(observations, config.window, config.min_history,
                              config.z_threshold, config.min_traded_grams)
    return add_evaluations(signals, calendar, config.sealed_start, config.sealed_end,
                           final_test=final_test, horizons=config.evaluation_horizons,
                           evaluation_end=None if final_test else config.development_end)


def run_stage3(normalized_path: Path = NORMALIZED, pair_path: Path = PAIRS,
               config_path: Path = CONFIG, contract_config: Path = CONTRACT_CONFIG,
               output_path: Path = OUTPUT, report_path: Path = REPORT,
               marker_path: Path = FINAL_TEST_MARKER,
               calendar: pd.DatetimeIndex | None = None, reference: Path | None = None,
               final_test: bool = False) -> tuple[int, str]:
    try:
        if final_test:
            raise Stage3Error("final-test evaluation must be run through `python -m pipeline.run_all --final-test`; direct Stage 3 final-test mode is disabled")
        if final_test and marker_path.exists():
            raise Stage3Error(f"sealed final-test marker already exists: {marker_path}; evaluation is one-time")
        config = load_stage3_config(config_path)
        if calendar is None:
            chosen = paths.discover_reference(reference)
            calendar = load_trading_calendar(chosen)
        normalized = pd.read_parquet(normalized_path)
        pair_data = pd.read_parquet(pair_path)
        observations = prepare_pair_observations(normalized, pair_data, calendar, config, contract_config)
        result = compute_signals(observations, config.window, config.min_history,
                                 config.z_threshold, config.min_traded_grams)
        result = add_evaluations(result, calendar, config.sealed_start, config.sealed_end,
                                 final_test=final_test, horizons=config.evaluation_horizons,
                                 evaluation_end=None if final_test else config.development_end)
        report_text = build_report(result, config, calendar, final_test,
                                   sensitivity_observations=observations)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        result[list(OUTPUT_COLUMNS)].to_parquet(output_path, index=False)
        report_path.write_text(report_text + "\n", encoding="utf-8")
        if final_test:
            notice = "FINAL TEST: sealed period evaluated. Do not change parameters afterwards."
            print("\n" + "!" * len(notice))
            print(notice)
            print("!" * len(notice))
            timestamp = datetime.now(timezone.utc).isoformat()
            digest = hashlib.sha256(config_path.read_bytes()).hexdigest()
            try:
                with marker_path.open("x", encoding="utf-8") as marker:
                    marker.write(f"timestamp_utc={timestamp}\nconfig_sha256={digest}\n")
            except FileExistsError as exc:
                raise Stage3Error(f"sealed final-test marker already exists: {marker_path}; evaluation is one-time") from exc
        print(report_text)
        print(f"Saved {len(result)} signal rows -> {output_path}")
        print(f"Saved Stage 3 report -> {report_path}")
        if final_test:
            print(f"Saved final-test marker -> {marker_path}")
        return 0, f"{len(result)} signal rows; report {report_path}"
    except (OSError, ValueError, KeyError, TypeError) as exc:
        message = f"Stage 3 failed: {exc}"
        print(message)
        return 1, message


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--normalized", type=Path, default=NORMALIZED)
    parser.add_argument("--pairs", type=Path, default=PAIRS)
    parser.add_argument("--config", type=Path, default=CONFIG)
    parser.add_argument("--contract-config", type=Path, default=CONTRACT_CONFIG)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--report", type=Path, default=REPORT)
    parser.add_argument("--marker", type=Path, default=FINAL_TEST_MARKER)
    parser.add_argument("--reference", type=Path)
    parser.add_argument("--final-test", action="store_true",
                        help="one-time sealed-period evaluation; parameters must not be changed afterwards")
    args = parser.parse_args(argv)
    code, _ = run_stage3(args.normalized, args.pairs, args.config, args.contract_config,
                         args.output, args.report, args.marker, reference=args.reference,
                         final_test=args.final_test)
    return code


if __name__ == "__main__":
    sys.exit(main())
