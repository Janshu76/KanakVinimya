"""Stage 4a signal diagnostics; descriptive research only, with no costs or P&L."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from . import paths, signals

INPUT = paths.PROCESSED_DIR / "signals.parquet"
OUTPUT = paths.PROCESSED_DIR / "stage4a_report.txt"
VIEWS = (
    ("COMBINED (HEADLINE)", pd.Timestamp("2026-09-01"), pd.Timestamp("2026-11-30")),
    ("SEPTEMBER", pd.Timestamp("2026-09-01"), pd.Timestamp("2026-09-30")),
    ("OCTOBER-NOVEMBER", pd.Timestamp("2026-10-01"), pd.Timestamp("2026-11-30")),
)
EXPECTED_PAIRS = ("GOLDPETAL/GOLDTEN", "GOLDGUINEA/GOLDTEN")
HORIZONS = (1, 3, 5)


class DiagnosticsError(ValueError):
    """Invalid or incomplete Stage 3 signal input."""


def signed_change(flag: float, entry_r: float, later_r: float) -> float:
    """Signed change in the flagged direction: -flag * (later - entry)."""
    return -float(flag) * (float(later_r) - float(entry_r))


def _date(value) -> pd.Timestamp:
    return pd.Timestamp(value).normalize()


def _series_lookup(frame: pd.DataFrame) -> dict[tuple[str, pd.Timestamp, pd.Timestamp], int]:
    return {(str(row.pair), _date(row.expiry), _date(row.trade_date)): idx
            for idx, row in frame.iterrows()}


def event_change(frame: pd.DataFrame, entry_row: pd.Series, calendar: pd.DatetimeIndex,
                 lookup: dict[tuple[str, pd.Timestamp, pd.Timestamp], int],
                 horizon: int, convention: str,
                 direction: float | None = None) -> tuple[float, str, pd.Timestamp | None, pd.Timestamp | None]:
    """Measure one event using calendar-session offsets within its pair/expiry."""
    if convention not in ("optimistic", "executable"):
        raise DiagnosticsError(f"unknown entry convention: {convention}")
    start = _date(entry_row.trade_date)
    positions = {date: i for i, date in enumerate(calendar)}
    if start not in positions:
        raise DiagnosticsError(f"signal date missing from calendar: {start.date()}")
    entry_pos = positions[start] + (1 if convention == "executable" else 0)
    exit_pos = entry_pos + horizon
    if entry_pos >= len(calendar) or exit_pos >= len(calendar):
        return float("nan"), "unavailable", None, None
    entry_date, exit_date = calendar[entry_pos], calendar[exit_pos]
    key = (str(entry_row.pair), _date(entry_row.expiry), entry_date)
    entry_idx = lookup.get(key)
    exit_idx = lookup.get((str(entry_row.pair), _date(entry_row.expiry), exit_date))
    if entry_idx is None or exit_idx is None:
        return float("nan"), "unavailable", entry_date, exit_date
    entry = frame.loc[entry_idx]
    later = frame.loc[exit_idx]
    if str(later.status) == "delivery_window":
        return float("nan"), "delivery_window", entry_date, exit_date
    # A finite Stage 3 R is available only when both legs traded; ghost-leg rows
    # retain NaN R. Thin traded rows remain valid observations here by design.
    if not math.isfinite(float(entry.R)) or not math.isfinite(float(later.R)):
        return float("nan"), "unavailable", entry_date, exit_date
    sign = float(entry_row.flag) if direction is None else float(direction)
    return signed_change(sign, float(entry.R), float(later.R)), "used", entry_date, exit_date


def leave_one_expiry_out(values: pd.DataFrame, value_column: str = "b_h3") -> list[float]:
    """Means after removing each expiry, using only available per-event values."""
    usable = values.dropna(subset=[value_column])
    output = []
    for expiry in sorted(usable.expiry.unique()):
        remaining = usable.loc[usable.expiry.ne(expiry), value_column]
        if len(remaining):
            output.append(float(remaining.mean()))
    return output


def permutation_fraction(raw_changes: np.ndarray, flags: np.ndarray,
                         repetitions: int = 5000, seed: int = 12345) -> tuple[float, float]:
    """One-sided sign-permutation fraction, with a reproducible random sign per event."""
    changes = np.asarray(raw_changes, dtype=float)
    actual_flags = np.asarray(flags, dtype=float)
    if len(changes) != len(actual_flags) or not len(changes):
        return float("nan"), float("nan")
    actual = float(np.mean(-actual_flags * changes))
    rng = np.random.default_rng(seed)
    draws = rng.choice(np.array([-1.0, 1.0]), size=(repetitions, len(changes)))
    simulated_means = np.mean(-draws * changes, axis=1)
    return actual, float(np.mean(simulated_means >= actual))


def _eligible_start_rows(frame: pd.DataFrame, start: pd.Timestamp, end: pd.Timestamp) -> pd.DataFrame:
    dates = pd.to_datetime(frame.trade_date).dt.normalize()
    mask = dates.between(start, end)
    mask &= frame.status.eq("ok") & np.isfinite(pd.to_numeric(frame.z, errors="coerce"))
    return frame.loc[mask].copy()


def _episodes(frame: pd.DataFrame, calendar: pd.DatetimeIndex,
              start: pd.Timestamp, end: pd.Timestamp) -> dict[str, list[dict]]:
    result = {pair: [] for pair in EXPECTED_PAIRS}
    period = frame.loc[pd.to_datetime(frame.trade_date).dt.normalize().between(
        start, end)].copy()
    for episode in signals.flagged_episodes(period, calendar):
        first = episode.iloc[0]
        pair = str(first.pair)
        if pair in result:
            result[pair].append({"rows": episode, "start": first, "length": len(episode)})
    for pair in EXPECTED_PAIRS:
        result[pair].sort(key=lambda item: _date(item["start"].trade_date))
    return result


def _fmt(value) -> str:
    return "NA" if value is None or pd.isna(value) else f"{float(value):.6f}"


def _episode_observations(frame: pd.DataFrame, episodes: list[dict], calendar: pd.DatetimeIndex,
                          lookup: dict) -> list[dict]:
    records = []
    for episode in episodes:
        row = episode["start"]
        rec = {"first_date": _date(row.trade_date), "sign": int(row.flag),
               "length": int(episode["length"]), "z": float(row.z), "R": float(row.R),
               "days_to_expiry": int(row.days_to_expiry), "expiry": _date(row.expiry),
               "pair": str(row.pair), "flag": float(row.flag)}
        for convention, prefix in (("optimistic", "a"), ("executable", "b")):
            for horizon in HORIZONS:
                change, reason, entry_date, exit_date = event_change(
                    frame, row, calendar, lookup, horizon, convention)
                rec[f"{prefix}_h{horizon}"] = change
                rec[f"{prefix}_h{horizon}_reason"] = reason
                rec[f"{prefix}_h{horizon}_entry_date"] = entry_date
                rec[f"{prefix}_h{horizon}_exit_date"] = exit_date
        records.append(rec)
    return records


def _dose_response(frame: pd.DataFrame, calendar: pd.DatetimeIndex, lookup: dict,
                   start: pd.Timestamp, end: pd.Timestamp) -> dict[str, list[dict]]:
    rows = _eligible_start_rows(frame, start, end)
    result = {}
    bins = ((0, 1, "[0,1)"), (1, 2, "[1,2)"), (2, 3, "[2,3)"), (3, math.inf, "[3+]"))
    for pair in EXPECTED_PAIRS:
        group = rows.loc[rows.pair.eq(pair)].copy()
        group["abs_z"] = pd.to_numeric(group.z).abs()
        group["direction"] = np.sign(pd.to_numeric(group.z))
        group["b_h3"] = np.nan
        group["b_h3_reason"] = "unavailable"
        for idx, row in group.iterrows():
            val, reason, _, _ = event_change(frame, row, calendar, lookup, 3, "executable",
                                             direction=float(row.direction))
            group.at[idx, "b_h3"] = val
            group.at[idx, "b_h3_reason"] = reason
        tables = []
        for low, high, label in bins:
            subset = group.loc[group.abs_z.ge(low) & group.abs_z.lt(high)]
            used = subset.b_h3.dropna()
            tables.append({"bin": label, "count": len(subset), "n_used": len(used),
                           "n_dropped": len(subset) - len(used),
                           "mean": float(used.mean()) if len(used) else float("nan")})
        result[pair] = tables
    return result


def _build_view_report(data: pd.DataFrame, calendar: pd.DatetimeIndex, lookup: dict,
                       view_name: str, start: pd.Timestamp, end: pd.Timestamp) -> str:
    episodes = _episodes(data, calendar, start, end)
    event_records = {pair: _episode_observations(data, episodes[pair], calendar, lookup)
                     for pair in EXPECTED_PAIRS}
    lines = [f"VIEW: {view_name}", f"Signal-date range: {start.date()} through {end.date()}.",
             "No costs, rupee P&L, or profitability claims are calculated.",
             "Episode boundaries reuse the Stage 3 same-sign, adjacent-session definition; only episode starts are events.",
             "Signed change = -flag * (R_later - R_entry); positive values are in the flagged reversion direction.",
             "Optimistic enters at t and exits h sessions after t. Executable enters at t+1 and exits h sessions after entry.",
             "Finite R represents both legs traded; thin traded rows are retained. Delivery-window exits are dropped.",
             "Pairs are always reported separately because they share the TEN leg."]

    for pair in EXPECTED_PAIRS:
        records = event_records[pair]
        lines.extend(["", f"PAIR: {pair}", f"Episode table (n episode starts={len(records)}):",
                      "first_date | sign | length | z | R | days_to_expiry | "
                      "a_h1 | a_h3 | a_h5 | b_h1 | b_h3 | b_h5"])
        for row in records:
            lines.append(f"{row['first_date'].date()} | {row['sign']:+d} | {row['length']} | {_fmt(row['z'])} | {_fmt(row['R'])} | {row['days_to_expiry']} | "
                         f"{_fmt(row['a_h1'])} | {_fmt(row['a_h3'])} | {_fmt(row['a_h5'])} | "
                         f"{_fmt(row['b_h1'])} | {_fmt(row['b_h3'])} | {_fmt(row['b_h5'])}")
        lines.extend(["Summary by entry convention and horizon:",
                      "convention | h | n_episodes | n_used | n_dropped | delivery_dropped | other_dropped | distinct_expiries | mean | median | share_positive | mean/(sd/sqrt(n)) [descriptive only, not a p-value]"])
        for prefix, convention in (("a", "optimistic"), ("b", "executable")):
            for horizon in HORIZONS:
                col = f"{prefix}_h{horizon}"
                vals = np.array([r[col] for r in records], dtype=float)
                used = vals[np.isfinite(vals)]
                dropped = len(vals) - len(used)
                delivery_dropped = sum(r[f"{prefix}_h{horizon}_reason"] == "delivery_window" for r in records)
                other_dropped = dropped - delivery_dropped
                expiries = len({r["expiry"] for r in records})
                mean = float(np.mean(used)) if len(used) else float("nan")
                median = float(np.median(used)) if len(used) else float("nan")
                share = float(np.mean(used > 0)) if len(used) else float("nan")
                sd = float(np.std(used, ddof=1)) if len(used) > 1 else float("nan")
                ratio = mean / (sd / math.sqrt(len(used))) if len(used) > 1 and sd > 0 else float("nan")
                lines.append(f"{convention} | {horizon} | {len(records)} | {len(used)} | {dropped} | {delivery_dropped} | {other_dropped} | {expiries} | {_fmt(mean)} | {_fmt(median)} | {_fmt(share)} | {_fmt(ratio)}")
        lines.extend(["Per-expiry contribution (h=3):",
                      "expiry | a_n_used | a_mean | a_n_dropped | b_n_used | b_mean | b_n_dropped"])
        expiry_values = sorted({r["expiry"] for r in records})
        for expiry in expiry_values:
            subset = [r for r in records if r["expiry"] == expiry]
            a = [r["a_h3"] for r in subset if math.isfinite(r["a_h3"])]
            b = [r["b_h3"] for r in subset if math.isfinite(r["b_h3"])]
            lines.append(f"{expiry.date()} | {len(a)} | {_fmt(np.mean(a) if a else float('nan'))} | {len(subset)-len(a)} | "
                         f"{len(b)} | {_fmt(np.mean(b) if b else float('nan'))} | {len(subset)-len(b)}")
        loo = leave_one_expiry_out(pd.DataFrame(records)) if records else []
        lines.append("Executable h=3 leave-one-expiry-out mean: " +
                     (f"min={_fmt(min(loo))}, max={_fmt(max(loo))}, expiries_removed={len(loo)}" if loo else "NA (insufficient usable expiries)"))
        lines.extend(["Episode-start days_to_expiry buckets (executable h=3):",
                      "bucket | count | n_used | n_dropped | mean_b_h3"])
        bucket_defs = ((0, 7, "0-7"), (8, 20, "8-20"), (21, 60, "21-60"), (61, math.inf, "61+"))
        for low, high, label in bucket_defs:
            subset = [r for r in records if low <= r["days_to_expiry"] <= high]
            values = [r["b_h3"] for r in subset if math.isfinite(r["b_h3"])]
            lines.append(f"{label} | {len(subset)} | {len(values)} | {len(subset)-len(values)} | {_fmt(np.mean(values) if values else float('nan'))}")

    lines.extend(["", "DOSE-RESPONSE — overlapping and descriptive (all eligible ok days; executable h=3):",
                  "pair | |z| bin | count | n_used | n_dropped | mean signed change"])
    dose = _dose_response(data, calendar, lookup, start, end)
    for pair in EXPECTED_PAIRS:
        for row in dose[pair]:
            lines.append(f"{pair} | {row['bin']} | {row['count']} | {row['n_used']} | {row['n_dropped']} | {_fmt(row['mean'])}")

    lines.extend(["", "Sign-permutation check (episode starts, executable h=3; 5,000 draws, seed=12345):",
                  "pair | n_used | actual_mean | fraction simulated means >= actual_mean"])
    for pair in EXPECTED_PAIRS:
        records = event_records[pair]
        usable = [r for r in records if math.isfinite(r["b_h3"])]
        raw_changes = []
        flags = []
        for row in usable:
            # signed_change = -flag * raw change, so recover raw R_exit - R_entry.
            raw_changes.append(-row["b_h3"] / row["flag"])
            flags.append(row["flag"])
        actual, fraction = permutation_fraction(np.array(raw_changes), np.array(flags))
        lines.append(f"{pair} | {len(usable)} | {_fmt(actual)} | {_fmt(fraction)}")

    calibr = _eligible_start_rows(data, start, end)
    lines.extend(["", "z calibration (eligible status=ok rows; share with |z|>=2):",
                  "by month:", "pair | month | n | exceedances | share"])
    for pair in EXPECTED_PAIRS:
        group = calibr.loc[calibr.pair.eq(pair)].copy()
        group["month"] = group.trade_date.dt.strftime("%Y-%m")
        months = (("2026-09", "Sep"), ("2026-10", "Oct"), ("2026-11", "Nov"))
        for month, label in months:
            if not (start.strftime("%Y-%m") <= month <= end.strftime("%Y-%m")):
                continue
            selected = group.loc[group.month.eq(month)]
            exceed = int(selected.z.abs().ge(2).sum())
            lines.append(f"{pair} | {label} | {len(selected)} | {exceed} | {_fmt(exceed/len(selected) if len(selected) else float('nan'))}")
    lines.extend(["by days_to_expiry bucket:", "pair | bucket | n | exceedances | share"])
    for pair in EXPECTED_PAIRS:
        group = calibr.loc[calibr.pair.eq(pair)]
        for low, high, label in ((0, 7, "0-7"), (8, 20, "8-20"),
                                 (21, 60, "21-60"), (61, math.inf, "61+")):
            selected = group.loc[group.days_to_expiry.between(low, high)]
            exceed = int(selected.z.abs().ge(2).sum())
            lines.append(f"{pair} | {label} | {len(selected)} | {exceed} | {_fmt(exceed/len(selected) if len(selected) else float('nan'))}")
    return "\n".join(lines)


def build_report(frame: pd.DataFrame) -> str:
    required = {"trade_date", "pair", "expiry", "days_to_expiry", "R", "z", "flag",
                "status", "eval_dR_1", "eval_dR_3", "eval_dR_5"}
    missing = required - set(frame.columns)
    if missing:
        raise DiagnosticsError(f"signals input missing columns: {', '.join(sorted(missing))}")
    data = frame.copy()
    data["trade_date"] = pd.to_datetime(data.trade_date).dt.normalize()
    data["expiry"] = pd.to_datetime(data.expiry).dt.normalize()
    # Stage 3 writes one row per pair observation. Use those observed trading
    # sessions as the calendar; never consult raw/reference files in Stage 4a.
    # Dates after the registered development end are never reported or evaluated.
    data = data.loc[data.trade_date.le(VIEWS[0][2])].copy()
    calendar = pd.DatetimeIndex(data.trade_date.unique()).sort_values()
    if calendar.empty:
        raise DiagnosticsError("signals input has no reportable trading dates")
    missing_pairs = set(EXPECTED_PAIRS) - set(data.pair.astype(str).unique())
    if missing_pairs:
        raise DiagnosticsError(f"signals input missing configured pairs: {', '.join(sorted(missing_pairs))}")
    lookup = _series_lookup(data)
    sections = ["STAGE 4a — SIGNAL DIAGNOSTICS (research-only)",
                "Three views are shown; combined is the headline. Values are descriptive; no tuning is performed.",
                "September dates are development data; dates after 2026-11-30 are sealed."]
    for name, start, end in VIEWS:
        sections.append(_build_view_report(data, calendar, lookup, name, start, end))
    return "\n\n".join(sections)


def run_diagnostics(input_path: Path = INPUT, output_path: Path = OUTPUT) -> tuple[int, str]:
    try:
        frame = pd.read_parquet(input_path)
        report = build_report(frame)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(report + "\n", encoding="utf-8")
        print(report)
        print(f"Saved research-only Stage 4a report -> {output_path}")
        return 0, f"research-only report written: {output_path}"
    except (OSError, ValueError, KeyError, TypeError) as exc:
        message = f"Stage 4a diagnostics failed: {exc}"
        print(message)
        return 1, message


def main() -> int:
    code, _ = run_diagnostics()
    return code


if __name__ == "__main__":
    sys.exit(main())
