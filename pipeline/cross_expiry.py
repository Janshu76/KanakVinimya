"""Same-day cross-expiry residual signal and descriptive 4a-style diagnostics."""
from __future__ import annotations

import math
import re

import numpy as np
import pandas as pd

from . import diagnostics, paths, signals
from .noise_stationarity import _prepared_pairs

SEAL = pd.Timestamp("2026-11-30")
VIEWS = (("SEPTEMBER", pd.Timestamp("2026-09-01"), pd.Timestamp("2026-09-30")),
         ("OCTOBER-NOVEMBER", pd.Timestamp("2026-10-01"), SEAL),
         ("COMBINED", pd.Timestamp("2026-09-01"), SEAL))
PAIRS = ("GOLDPETAL/GOLDTEN", "GOLDGUINEA/GOLDTEN")
RULE = ("PROMISING only if executable h=3 mean >= 0.0005 in BOTH the September and the Oct-Nov sub-periods "
        "AND the sign-permutation fraction <= 0.10 on the combined sample. Otherwise print "
        "\"NOT PROMISING - stop signal search on this data\"")


def residual_panel(pair_frame: pd.DataFrame) -> pd.DataFrame:
    """Own-expiry R minus median eligible R among >=2 peers on the same date."""
    data = _prepared_pairs(pair_frame)
    data["peer_median"] = np.nan
    data["n_peers"] = 0
    for idx, row in data.iterrows():
        if not bool(row.eligible):
            continue
        peers = data.loc[data.pair.eq(row.pair) & data.trade_date.eq(row.trade_date) &
                         data.expiry.ne(row.expiry) & data.eligible, "R"]
        data.at[idx, "n_peers"] = len(peers)
        if len(peers) >= 2:
            data.at[idx, "peer_median"] = float(peers.median())
    data["residual_R"] = data.R - data.peer_median
    data.loc[data.n_peers.lt(2), "residual_R"] = np.nan
    return data


def build_residual_signals(pair_frame: pd.DataFrame) -> pd.DataFrame:
    data = residual_panel(pair_frame)
    obs = pd.DataFrame({
        "trade_date": data.trade_date, "pair": data.pair, "expiry": data.expiry,
        "days_to_expiry": (data.expiry - data.trade_date).dt.days,
        "R": data.residual_R, "in_delivery_window": data.in_delivery_window.astype(bool),
        "traded_a": data.volume_lots_a.gt(0), "traded_b": data.volume_lots_b.gt(0),
        "traded_grams_a": data.traded_grams_a, "traded_grams_b": data.traded_grams_b,
        "volume_lots_a": data.volume_lots_a, "volume_lots_b": data.volume_lots_b,
        "oi_lots_a": pd.to_numeric(data.get("oi_lots_a", 0), errors="coerce").fillna(0) if isinstance(data.get("oi_lots_a", 0), pd.Series) else 0,
        "oi_lots_b": pd.to_numeric(data.get("oi_lots_b", 0), errors="coerce").fillna(0) if isinstance(data.get("oi_lots_b", 0), pd.Series) else 0,
    })
    cfg = signals.load_stage3_config()
    out = signals.compute_signals(obs, window=cfg.window, min_history=cfg.min_history,
                                  z_threshold=cfg.z_threshold, min_traded_grams=cfg.min_traded_grams)
    no_peers = data.n_peers.lt(2) & data.eligible
    out.loc[no_peers.to_numpy(), "status"] = "insufficient_peers"
    out["n_peers"] = data.n_peers.to_numpy()
    out["peer_median"] = data.peer_median.to_numpy()
    out["R_original"] = data.R.to_numpy()
    return out.loc[pd.to_datetime(out.trade_date).le(SEAL)].sort_values(
        ["pair", "expiry", "trade_date"]).reset_index(drop=True)


def _lookup(frame):
    return diagnostics._series_lookup(frame)


def _episodes_once(frame, calendar):
    episodes = []
    for ep in signals.flagged_episodes(frame, calendar):
        first = ep.iloc[0]
        episodes.append({"rows": ep, "start": first, "length": len(ep),
                         "pair": str(first.pair), "expiry": pd.Timestamp(first.expiry).normalize()})
    return sorted(episodes, key=lambda e: (e["pair"], e["start"].trade_date, e["expiry"]))


def _event_records(frame, episodes, calendar, lookup):
    records = []
    for ep in episodes:
        row = ep["start"]
        rec = {"first_date": pd.Timestamp(row.trade_date).normalize(), "pair": str(row.pair),
               "expiry": pd.Timestamp(row.expiry).normalize(), "flag": float(row.flag),
               "sign": int(row.flag), "length": int(ep["length"]), "z": float(row.z),
               "R": float(row.R), "days_to_expiry": int(row.days_to_expiry)}
        for convention, prefix in (("optimistic", "a"), ("executable", "b")):
            for h in (1, 3, 5):
                value, reason, entry, exit_date = diagnostics.event_change(frame, row, calendar, lookup, h, convention)
                rec[f"{prefix}_h{h}"] = value
                rec[f"{prefix}_h{h}_reason"] = reason
        records.append(rec)
    return records


def _fmt(x):
    if x is None:
        return "NA"
    if isinstance(x, (str, bytes, bool)):
        raise ValueError(f"report numeric cell must be numeric or NA, got {x!r}")
    return "NA" if not np.isfinite(float(x)) else f"{float(x):.6f}"


_NUMBER = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")
_NUMERIC_HEADER = re.compile(
    r"(^|\b)(n(?:_\w+)?|count|observations|episodes|length|sign|flag|h|days_to_expiry|"
    r"distinct_expiries|n_used|n_dropped|exceedances|eligible|finite_z|flags_[+-]?\d+|"
    r"mean|median|share\w*|phi|half-life|p-value|autocorrelation|lag1|residual_r|"
    r"relative_spread|z|r|a_h\d|b_h\d|slippage_bps|trades|gross|fees|net|"
    r"skipped|ignored|win_rate|turnover|notional)(\b|$)", re.IGNORECASE)
_TABLE_HEADER_CELLS = {"n", "count", "observations", "episodes", "length", "sign", "flag", "h",
                       "distinct_expiries", "n_used", "n_dropped", "exceedances", "eligible", "finite_z",
                       "mean", "median", "share", "mean_pct", "std_pct", "phi", "half-life",
                       "p-value", "autocorrelation", "lag1", "residual_r", "r", "z", "gross", "fees", "net",
                       "pair", "view", "expiry", "date", "first_date", "signal_date", "trade_date",
                       "variant", "bucket", "month", "tercile", "convention", "slippage_bps", "model",
                       "|z| bin", "mean signed change", "mean_b_h3", "n_episodes"}


def validate_report_numeric_columns(report: str) -> None:
    """Reject a report table if a numeric column contains nonnumeric text."""
    lines = report.splitlines()
    for i, header in enumerate(lines):
        if " | " not in header:
            continue
        names = [part.strip() for part in header.split(" | ")]
        if len(names) < 2:
            continue
        if not any(name.casefold() in _TABLE_HEADER_CELLS for name in names):
            continue
        data_rows = []
        for row in lines[i + 1:]:
            if " | " not in row:
                break
            cells = [part.strip() for part in row.split(" | ")]
            if len(cells) != len(names):
                break
            if any(cell.casefold() in _TABLE_HEADER_CELLS for cell in cells):
                break
            data_rows.append(cells)
        for column, name in enumerate(names):
            if re.search(r"\b(bin|bucket|pair|expiry|date|view|convention|tercile|label)\b", name, re.IGNORECASE):
                continue
            is_numeric = bool(_NUMERIC_HEADER.search(name)) or any(
                _NUMBER.fullmatch(row[column]) for row in data_rows)
            if not is_numeric:
                continue
            for offset, row in enumerate(data_rows, start=1):
                value = row[column]
                if value.upper() != "NA" and not _NUMBER.fullmatch(value):
                    raise ValueError(
                        f"non-numeric report cell at line {i + offset + 1}, "
                        f"column {name!r}: {value!r}")


def _trimmed_mean(values, proportion=.10):
    x=np.sort(np.asarray(values,dtype=float)); x=x[np.isfinite(x)]
    cut=int(math.floor(len(x)*proportion))
    return float(np.mean(x[cut:len(x)-cut])) if len(x) and len(x)-2*cut>0 else np.nan


def _winsorized_mean(values, lower=.05, upper=.95):
    x=np.asarray(values,dtype=float); x=x[np.isfinite(x)]
    if not len(x): return np.nan
    lo,hi=np.quantile(x,[lower,upper]); return float(np.mean(np.clip(x,lo,hi)))


def decision_rule_pass(september_means, octnov_means, combined_permutation) -> bool:
    vals = list(september_means.values()) + list(octnov_means.values()) + list(combined_permutation.values())
    return bool(vals) and all(np.isfinite(v) and v >= .0005 for v in september_means.values()) and \
        all(np.isfinite(v) and v >= .0005 for v in octnov_means.values()) and \
        all(np.isfinite(v) and v <= .10 for v in combined_permutation.values())


def _diagnostic_section(frame, records, calendar, view, start, end):
    selected = [r for r in records if start <= r["first_date"] <= end]
    lines = [f"VIEW: {view}", "Episodes computed once over the combined development period; assigned by episode-start date.",
             "Pairs are separate; same-day cross-expiry residuals use only other eligible expiries on that date."]
    lookup = _lookup(frame)
    for pair in PAIRS:
        rows = [r for r in selected if r["pair"] == pair]
        lines.extend(["", f"PAIR: {pair}", f"Episode table (n={len(rows)}):",
                      "first_date | expiry | sign | length | z | residual_R | days_to_expiry | a_h1 | a_h3 | a_h5 | b_h1 | b_h3 | b_h5"])
        for r in rows:
            lines.append(" | ".join([r["first_date"].date().isoformat(), r["expiry_label"],
                f"{r['sign']:+d}", str(r["length"]), _fmt(r["z"]), _fmt(r["R"]), str(r["days_to_expiry"]),
                *[_fmt(r[f"{p}_h{h}"]) for p in ("a", "b") for h in (1, 3, 5)]]))
        lines.extend(["Summary:", "convention | h | episodes | n_used | n_dropped | distinct_expiries | mean | median | share_positive | mean/(sd/sqrt(n)) descriptive"])
        for prefix, label in (("a", "optimistic"), ("b", "executable")):
            for h in (1, 3, 5):
                vals = np.array([r[f"{prefix}_h{h}"] for r in rows], dtype=float)
                vals = vals[np.isfinite(vals)]
                mean = float(vals.mean()) if len(vals) else np.nan
                sd = float(vals.std(ddof=1)) if len(vals) > 1 else np.nan
                ratio = mean / (sd / math.sqrt(len(vals))) if len(vals) > 1 and sd > 0 else np.nan
                distinct_expiries = int(len({r["expiry"] for r in rows}))
                lines.append(f"{label} | {h} | {len(rows)} | {len(vals)} | {len(rows)-len(vals)} | {distinct_expiries:d} | {_fmt(mean)} | {_fmt(np.median(vals) if len(vals) else np.nan)} | {_fmt(np.mean(vals>0) if len(vals) else np.nan)} | {_fmt(ratio)}")
        lines.extend(["Per-expiry contribution and executable h=3 leave-one-expiry-out:", "expiry | n_used | mean_b_h3 | leave-one-out mean"])
        usable_expiries = sorted({r["expiry"] for r in rows})
        loo = []
        for expiry in usable_expiries:
            vals = [r["b_h3"] for r in rows if r["expiry"] == expiry and np.isfinite(r["b_h3"])]
            remaining = [r["b_h3"] for r in rows if r["expiry"] != expiry and np.isfinite(r["b_h3"])]
            mean = float(np.mean(vals)) if vals else np.nan
            loo_mean = float(np.mean(remaining)) if remaining else np.nan
            if np.isfinite(loo_mean): loo.append(loo_mean)
            labels = {e: f"E{i:02d}" for i, e in enumerate(sorted(frame.loc[frame.pair.eq(pair), "expiry"].unique()), 1)}
            lines.append(f"{labels.get(expiry, 'NA')} | {len(vals)} | {_fmt(mean)} | {_fmt(loo_mean)}")
        lines.append(f"LOO range: min={_fmt(min(loo) if loo else np.nan)} | max={_fmt(max(loo) if loo else np.nan)}")
        lines.extend(["Episode-start days_to_expiry buckets (executable h=3):", "bucket | count | n_used | mean"])
        for low, high, label in ((0, 7, "0-7"), (8, 20, "8-20"), (21, 60, "21-60"), (61, 10**9, "61+")):
            subset = [r for r in rows if low <= r["days_to_expiry"] <= high]
            vals = [r["b_h3"] for r in subset if np.isfinite(r["b_h3"])]
            lines.append(f"{label} | {len(subset)} | {len(vals)} | {_fmt(np.mean(vals) if vals else np.nan)}")
        lines.extend(["Dose-response — overlapping and descriptive (all eligible ok days, direction=sign(z), executable h=3):",
                      "|z| bin | count | n_used | n_dropped | mean signed change"])
        eligible = frame.loc[frame.pair.eq(pair) & frame.status.eq("ok") &
                             frame.trade_date.between(start, end)].copy()
        eligible["abs_z"] = pd.to_numeric(eligible.z, errors="coerce").abs()
        for low, high, label in ((0, 1, "[0,1)"), (1, 2, "[1,2)"), (2, 3, "[2,3)"), (3, math.inf, "[3+]")):
            subset = eligible.loc[eligible.abs_z.ge(low) & eligible.abs_z.lt(high)]
            values = []
            for _, signal_row in subset.iterrows():
                value, _, _, _ = diagnostics.event_change(frame, signal_row, calendar, lookup, 3,
                                                           "executable", direction=float(np.sign(signal_row.z)))
                if np.isfinite(value):
                    values.append(value)
            lines.append(f"{label} | {len(subset)} | {len(values)} | {len(subset)-len(values)} | {_fmt(np.mean(values) if values else np.nan)}")
        used_rows = [r for r in rows if np.isfinite(r["b_h3"])]
        # Sign permutation re-randomizes the direction against each event's actual R change.
        raw_changes = []
        flags = []
        for r in used_rows:
            startrow = frame.loc[lookup[(pair, r["expiry"], r["first_date"])]]
            _, _, entrydate, exitdate = diagnostics.event_change(frame, startrow, calendar, lookup, 3, "executable", direction=1)
            if entrydate is None or exitdate is None: continue
            ei = lookup.get((pair, r["expiry"], entrydate)); xi = lookup.get((pair, r["expiry"], exitdate))
            if ei is not None and xi is not None:
                raw_changes.append(float(frame.loc[xi, "R"] - frame.loc[ei, "R"]))
                flags.append(r["flag"])
        actual, fraction = diagnostics.permutation_fraction(np.asarray(raw_changes), np.asarray(flags)) if raw_changes else (np.nan, np.nan)
        lines.append(f"Sign permutation (5000, seed 12345): n={len(raw_changes)} | actual_mean={_fmt(actual)} | fraction_draws_ge_actual={_fmt(fraction)}")
        lines.extend(["z calibration, share |z|>=2:", "month | n | exceedances | share"])
        elig = frame.loc[frame.pair.eq(pair) & frame.status.eq("ok") & frame.trade_date.between(start, end)].copy()
        for month in sorted(elig.trade_date.dt.strftime("%Y-%m").unique()):
            z = pd.to_numeric(elig.loc[elig.trade_date.dt.strftime("%Y-%m").eq(month), "z"], errors="coerce").dropna()
            lines.append(f"{month} | {len(z)} | {int(z.abs().ge(2).sum())} | {_fmt(z.abs().ge(2).mean() if len(z) else np.nan)}")
        lines.extend(["days_to_expiry bucket | n | exceedances | share"])
        for low, high, label in ((0, 7, "0-7"), (8, 20, "8-20"), (21, 60, "21-60"), (61, 10**9, "61+")):
            z = pd.to_numeric(elig.loc[elig.days_to_expiry.between(low, high), "z"], errors="coerce").dropna()
            lines.append(f"{label} | {len(z)} | {int(z.abs().ge(2).sum())} | {_fmt(z.abs().ge(2).mean() if len(z) else np.nan)}")
    report = "\n".join(lines)
    validate_report_numeric_columns(report)
    return report


def build_cross_expiry_report(residual_signals: pd.DataFrame, baseline_signals: pd.DataFrame | None = None) -> str:
    frame = residual_signals.copy()
    frame["trade_date"] = pd.to_datetime(frame.trade_date).dt.normalize()
    frame["expiry"] = pd.to_datetime(frame.expiry).dt.normalize()
    frame = frame.loc[frame.trade_date.le(SEAL)].copy()
    calendar = pd.DatetimeIndex(sorted(frame.trade_date.unique()))
    eps = _episodes_once(frame, calendar)
    records = _event_records(frame, eps, calendar, _lookup(frame))
    expiry_labels = {pair: {expiry: f"E{i:02d}" for i, expiry in enumerate(
        sorted(frame.loc[frame.pair.eq(pair), "expiry"].unique()), 1)} for pair in PAIRS}
    for record in records:
        record["expiry_label"] = expiry_labels[record["pair"]][record["expiry"]]
    lines = ["STAGE 4c — CROSS-EXPIRY RESIDUAL SIGNAL (variant 2)",
             "Dates after 2026-11-30 are sealed and excluded. Signals use Stage 3 rules: window=20, min_history=10, |z|>=2, liquidity=100g, same Stage 3 episode definition.",
             "Residual = own expiry R minus median of at least two OTHER eligible same-day expiries; no future data is used.",
             "Three views are partitions of episodes computed once over the combined development period, assigned by episode-start date."]
    for name, start, end in VIEWS:
        lines.append(_diagnostic_section(frame, records, calendar, name, start, end))
    # Pre-registered decision evaluated per pair, preserving the no-pooling rule.
    sep = {}; octnov = {}; perm = {}
    for pair in PAIRS:
        for name, start, end in VIEWS:
            subset = [r for r in records if r["pair"] == pair and start <= r["first_date"] <= end]
            vals = [r["b_h3"] for r in subset if np.isfinite(r["b_h3"])]
            if name == "SEPTEMBER": sep[pair] = float(np.mean(vals)) if vals else np.nan
            if name == "OCTOBER-NOVEMBER": octnov[pair] = float(np.mean(vals)) if vals else np.nan
            if name == "COMBINED":
                # Reproduce combined permutation exactly for the rule.
                raw=[]; flags=[]; lookup=_lookup(frame)
                for r in subset:
                    if not np.isfinite(r["b_h3"]): continue
                    row=frame.loc[lookup[(pair,r["expiry"],r["first_date"])]]
                    _,_,ed,xd=diagnostics.event_change(frame,row,calendar,lookup,3,"executable",direction=1)
                    if ed is None or xd is None: continue
                    ei=lookup.get((pair,r["expiry"],ed)); xi=lookup.get((pair,r["expiry"],xd))
                    if ei is not None and xi is not None:
                        raw.append(float(frame.loc[xi,"R"]-frame.loc[ei,"R"])); flags.append(r["flag"])
                _,perm[pair]=diagnostics.permutation_fraction(np.asarray(raw),np.asarray(flags)) if raw else (np.nan,np.nan)
    passed=decision_rule_pass(sep,octnov,perm)
    lines.extend(["", "PRE-REGISTERED DECISION RULE", RULE,
                  "Pair | September executable h=3 mean | Oct-Nov executable h=3 mean | combined permutation fraction | result"])
    for pair in PAIRS:
        ok=np.isfinite(sep.get(pair,np.nan)) and sep[pair]>=.0005 and np.isfinite(octnov.get(pair,np.nan)) and octnov[pair]>=.0005 and np.isfinite(perm.get(pair,np.nan)) and perm[pair]<=.10
        lines.append(f"{pair} | {_fmt(sep.get(pair,np.nan))} | {_fmt(octnov.get(pair,np.nan))} | {_fmt(perm.get(pair,np.nan))} | {'PASS' if ok else 'FAIL'}")
    lines.append("Overall: " + ("PROMISING" if passed else "NOT PROMISING - stop signal search on this data"))
    lines.extend(["", "OUTLIER SENSITIVITY — executable h=3 episode-start changes; descriptive only",
                  "variant | pair | view | n | median | 10% trimmed mean | 5th/95th winsorized mean"])
    if baseline_signals is not None:
        base=baseline_signals.copy(); base.trade_date=pd.to_datetime(base.trade_date).dt.normalize(); base.expiry=pd.to_datetime(base.expiry).dt.normalize(); base=base.loc[base.trade_date.le(SEAL)].copy()
        for variant, sigframe in (("baseline z-score",base),("cross-expiry residual z-score",frame)):
            cal=pd.DatetimeIndex(sorted(sigframe.trade_date.unique())); all_eps=_episodes_once(sigframe,cal); vals=_event_records(sigframe,all_eps,cal,_lookup(sigframe))
            for view,start,end in VIEWS:
                for pair in PAIRS:
                    x=np.array([r["b_h3"] for r in vals if r["pair"]==pair and start<=r["first_date"]<=end and np.isfinite(r["b_h3"])],dtype=float)
                    lines.append(f"{variant} | {pair} | {view} | {len(x)} | {_fmt(np.median(x) if len(x) else np.nan)} | {_fmt(_trimmed_mean(x))} | {_fmt(_winsorized_mean(x))}")
    lines.append("Variants tried: 2 (baseline z-score; cross-expiry residual z-score)")
    report = "\n".join(lines)
    validate_report_numeric_columns(report)
    return report
