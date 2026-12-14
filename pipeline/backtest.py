"""Stage 4b research backtest. Dates after 2026-11-30 are never read for trading."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from . import costs, normalize, paths

SIGNALS = paths.PROCESSED_DIR / "signals.parquet"
NORMALIZED = paths.PROCESSED_DIR / "gold_normalized.parquet"
PAIRS = paths.PROCESSED_DIR / "pairs.parquet"
TRADES = paths.PROCESSED_DIR / "trades.parquet"
REPORT = paths.PROCESSED_DIR / "backtest_report.txt"
SEAL = pd.Timestamp("2026-11-30")
VIEWS = (("COMBINED (HEADLINE)", pd.Timestamp("2026-09-01"), SEAL),
         ("SEPTEMBER", pd.Timestamp("2026-09-01"), pd.Timestamp("2026-09-30")),
         ("OCTOBER-NOVEMBER", pd.Timestamp("2026-10-01"), SEAL))
PAIRS_CONFIG = {"GOLDPETAL/GOLDTEN": ("GOLDPETAL", "GOLDTEN", (10, 1)),
                "GOLDGUINEA/GOLDTEN": ("GOLDGUINEA", "GOLDTEN", (5, 4))}


def _session_frame(signals: pd.DataFrame, normalized: pd.DataFrame, pair_data: pd.DataFrame,
                   pair: str, expiry: pd.Timestamp, a: str, b: str,
                   end_date: pd.Timestamp = SEAL) -> pd.DataFrame:
    # Filter before any joins so dates beyond the seal cannot enter evaluation.
    s = signals[(signals.pair == pair) & (pd.to_datetime(signals.expiry) == expiry) &
                (pd.to_datetime(signals.trade_date) <= end_date)].copy()
    x = normalized[(normalized.symbol.isin([a, b])) &
                   (pd.to_datetime(normalized.expiry) == expiry) &
                   (pd.to_datetime(normalized.trade_date) <= end_date)].copy()
    x = x[x.traded.astype(bool) & np.isfinite(pd.to_numeric(x.close, errors="coerce"))]
    x = x.pivot_table(index="trade_date", columns="symbol", values="close", aggfunc="first")
    x.index = pd.to_datetime(x.index).normalize()
    t = normalized[(normalized.symbol.isin([a, b])) & (pd.to_datetime(normalized.expiry) == expiry) &
                   (pd.to_datetime(normalized.trade_date) <= end_date)].copy()
    t = t.pivot_table(index="trade_date", columns="symbol", values="traded", aggfunc="first")
    t.index = pd.to_datetime(t.index).normalize()
    x = x.join(t.add_suffix("_traded"), how="outer")
    p = pair_data[(pair_data.symbol_a == a) & (pair_data.symbol_b == b) &
                  (pd.to_datetime(pair_data.expiry_a) == expiry) & (pd.to_datetime(pair_data.expiry_b) == expiry) &
                  (pd.to_datetime(pair_data.trade_date) <= end_date)].copy()
    p["trade_date"] = pd.to_datetime(p.trade_date).dt.normalize()
    p = p.set_index("trade_date")
    x["in_delivery_window"] = p.in_delivery_window.reindex(x.index).fillna(False).astype(bool)
    x = x.join(s.set_index(pd.to_datetime(s.trade_date).dt.normalize())[["R", "flag", "status"]], how="outer")
    x.index = pd.to_datetime(x.index).normalize()
    x = x.loc[x.index <= end_date].sort_index()
    x["valid"] = (x[a].notna() & x[b].notna() & x[f"{a}_traded"].fillna(False).astype(bool) &
                    x[f"{b}_traded"].fillna(False).astype(bool) & ~x.in_delivery_window)
    return x


def _make_candidate(row, sessions: pd.DataFrame, calendar: pd.DatetimeIndex, expiry: pd.Timestamp,
                    pair: str, a: str, b: str, units: tuple[int, int], multiplier: int,
                    h: int, specs: dict, models, cfg, slippage_grid,
                    end_date: pd.Timestamp = SEAL) -> tuple[dict | None, str]:
    signal_date = pd.Timestamp(row.trade_date).normalize()
    pos = calendar.get_indexer([signal_date])[0]
    if pos < 0 or pos + 1 >= len(calendar):
        return None, "no next session"
    entry_date = calendar[pos + 1]
    if entry_date not in sessions.index or not bool(sessions.loc[entry_date, "valid"]):
        return None, "entry missing, ghost, or in delivery window"
    entry_pos = calendar.get_indexer([entry_date])[0]
    desired_pos = entry_pos + h
    desired = calendar[desired_pos] if desired_pos < len(calendar) else None
    valid_dates = sessions.index[sessions.valid]
    win_dates = sessions.index[sessions.in_delivery_window]
    cutoff = win_dates.min() if len(win_dates) else (calendar[-1] + pd.Timedelta(days=1))
    # Never carry a position through the first delivery-window session.
    after = [d for d in valid_dates if desired is not None and d >= desired and d < cutoff]
    if after:
        exit_date = after[0]
    else:
        before = [d for d in valid_dates if entry_date < d < cutoff]
        if not before:
            return None, "no valid exit before delivery window or data boundary"
        exit_date = before[-1]
    if exit_date == entry_date:
        return None, "forced exit equals entry"
    assert not bool(sessions.loc[exit_date, "in_delivery_window"]), "position held into delivery window"
    sign = int(row.flag)
    lot_a, lot_b = units[0] * multiplier, units[1] * multiplier
    side_a = "SELL" if sign == 1 else "BUY"
    side_b = "BUY" if sign == 1 else "SELL"
    pa0, pb0 = float(sessions.loc[entry_date, a]), float(sessions.loc[entry_date, b])
    pa1, pb1 = float(sessions.loc[exit_date, a]), float(sessions.loc[exit_date, b])
    scale_a = specs[a].lot_grams / specs[a].quote_grams
    scale_b = specs[b].lot_grams / specs[b].quote_grams
    gross_a = (pa1 - pa0) * scale_a * lot_a * (1 if side_a == "BUY" else -1)
    gross_b = (pb1 - pb0) * scale_b * lot_b * (1 if side_b == "BUY" else -1)
    orders = [(side_a, pa0, scale_a * lot_a), (side_b, pb0, scale_b * lot_b),
              ("BUY" if side_a == "SELL" else "SELL", pa1, scale_a * lot_a),
              ("BUY" if side_b == "SELL" else "SELL", pb1, scale_b * lot_b)]
    turnovers = [price * quantity for _, price, quantity in orders]
    fees_by_model = {model.name: sum(costs.order_fees(cfg, model, side, turnover)["total"]
                                      for (side, _, _), turnover in zip(orders, turnovers)) for model in models}
    record = {"pair": pair, "expiry": expiry, "signal_date": signal_date, "entry_date": entry_date,
              "exit_date": exit_date, "flag": sign, "multiplier": multiplier, "horizon": h,
              "lots_a": lot_a, "lots_b": lot_b, "close_a_entry": pa0, "close_b_entry": pb0,
              "close_a_exit": pa1, "close_b_exit": pb1, "gross": gross_a + gross_b,
              "gross_a": gross_a, "gross_b": gross_b, "leg_notional": sum(turnovers),
              "turnover": sum(turnovers), "fees_by_model": fees_by_model,
              "orders": orders, "turnovers": turnovers}
    return record, ""


def _metrics(records: list[dict], model_name: str, slippage: float) -> dict:
    records = sorted(records, key=lambda r: (r["exit_date"], r["entry_date"], r["expiry"]))
    gross = np.array([r["gross"] for r in records], dtype=float)
    fees = np.array([r["fees_by_model"][model_name] for r in records], dtype=float)
    slips = np.array([sum(costs.slippage_cost(t, slippage) for t in r["turnovers"]) for r in records])
    net = gross - fees - slips
    cumulative = np.r_[0.0, np.cumsum(net)]
    dd = cumulative - np.maximum.accumulate(cumulative)
    return {"trades": len(records), "gross": gross.sum(), "fees": fees.sum(), "slippage": slips.sum(),
            "net": net.sum(), "mean": net.mean() if len(net) else float("nan"),
            "median": np.median(net) if len(net) else float("nan"),
            "win_rate": float((net > 0).mean()) if len(net) else float("nan"),
            "fees_pct_notional": 100 * fees.sum() / sum(r["leg_notional"] for r in records) if records else float("nan"),
            "max_drawdown": dd.min() if len(dd) else float("nan"),
            "worst": net.min() if len(net) else float("nan"),
            "breakeven_bps": 10000 * (gross.sum() - fees.sum()) / sum(r["turnover"] for r in records) if records else float("nan"),
            "net_values": net}


def _fmt(x) -> str:
    return "NA" if not math.isfinite(float(x)) else f"{float(x):.4f}"


def position_still_open(open_until: dict[pd.Timestamp, pd.Timestamp], expiry: pd.Timestamp,
                        signal_date: pd.Timestamp) -> bool:
    """A signal before the existing position's close cannot open another trade."""
    return expiry in open_until and pd.Timestamp(signal_date) < pd.Timestamp(open_until[expiry])


def opposite_direction_gross(gross: float) -> float:
    return -float(gross)


def partition_by_entry_date(records: list[dict], start: pd.Timestamp,
                            end: pd.Timestamp) -> list[dict]:
    """Select executions in a report view by entry date from one combined run."""
    return [r for r in records if pd.Timestamp(start) <= pd.Timestamp(r["entry_date"]) <= pd.Timestamp(end)]


def run_backtest(signal_path: Path = SIGNALS, normalized_path: Path = NORMALIZED,
                 pairs_path: Path = PAIRS, costs_path: Path = costs.CONFIG,
                 contracts_path: Path = paths.ROOT / "config" / "contracts.yaml",
                 trades_path: Path = TRADES, report_path: Path = REPORT,
                 end_date: pd.Timestamp = SEAL, views=None, emit: bool = True,
                 development_end: pd.Timestamp = SEAL) -> tuple[int, str]:
    try:
        cfg = costs.load_costs(costs_path)
        specs = normalize.load_contracts(contracts_path)
        sig = pd.read_parquet(signal_path)
        norm = pd.read_parquet(normalized_path)
        pair_data = pd.read_parquet(pairs_path)
        # Hard seal: trim all datasets before any date-level calculation.
        end_date = pd.Timestamp(end_date).normalize()
        development_end = pd.Timestamp(development_end).normalize()
        sig = sig[pd.to_datetime(sig.trade_date) <= end_date].copy()
        norm = norm[pd.to_datetime(norm.trade_date) <= end_date].copy()
        pair_data = pair_data[pd.to_datetime(pair_data.trade_date) <= end_date].copy()
        sig["trade_date"] = pd.to_datetime(sig.trade_date).dt.normalize()
        sig["expiry"] = pd.to_datetime(sig.expiry).dt.normalize()
        norm["trade_date"] = pd.to_datetime(norm.trade_date).dt.normalize()
        norm["expiry"] = pd.to_datetime(norm.expiry).dt.normalize()
        calendar = pd.DatetimeIndex(sorted(sig.trade_date.unique()))
        active_views = tuple(views) if views is not None else VIEWS
        all_trades, lines = [], ["STAGE 4b — COST MODEL + BACKTEST (research-only)",
            "Three views: combined headline, September, Oct-Nov. September and Oct-Nov partition one combined simulation by ENTRY DATE.",
            f"Signal dates and all execution/evaluation dates are capped at {end_date.date()}.",
            "No Sharpe or annualisation. Sample spans one regime; trades overlap in time.",
            f"Brokerage models (all shown; headline zerodha_style): {', '.join(m.name for m in cfg.brokerage_models)}",
            f"Slippage grid (bps): {', '.join(map(str, cfg.slippage_bps_grid))}"]
        scenario_cache, count_cache = {}, {}
        all_start, all_end = min(v[1] for v in active_views), max(v[2] for v in active_views)
        for pair, (a, b, units) in PAIRS_CONFIG.items():
            session_cache = {}
            all_signals = sig[(sig.pair == pair) & sig.trade_date.between(all_start, all_end) &
                              sig.flag.isin([1, -1]) & sig.status.eq("ok")].sort_values("trade_date")
            for h in (3, 1, 5):
                for multiplier in (1, 5, 20):
                    records, skipped_dates, ignored_dates, open_until = [], [], [], {}
                    for row in all_signals.itertuples(index=False):
                        expiry = pd.Timestamp(row.expiry)
                        if expiry not in session_cache:
                            session_cache[expiry] = _session_frame(sig, norm, pair_data, pair, expiry, a, b, end_date)
                        session = session_cache[expiry]
                        if position_still_open(open_until, expiry, pd.Timestamp(row.trade_date)):
                            ignored_dates.append(pd.Timestamp(row.trade_date))
                            continue
                        signal_day = pd.Timestamp(row.trade_date).normalize()
                        if signal_day <= development_end:
                            candidate_calendar = calendar[calendar <= development_end]
                            candidate_sessions = session.loc[session.index <= development_end]
                            candidate_end = development_end
                        else:
                            candidate_calendar = calendar
                            candidate_sessions = session
                            candidate_end = end_date
                        candidate, reason = _make_candidate(row, candidate_sessions, candidate_calendar, expiry, pair,
                                                            a, b, units, multiplier, h, specs,
                                                            cfg.brokerage_models, cfg,
                                                            cfg.slippage_bps_grid, candidate_end)
                        if candidate is None:
                            skipped_dates.append(pd.Timestamp(row.trade_date))
                            continue
                        records.append(candidate)
                        open_until[expiry] = candidate["exit_date"]
                    scenario_cache[(pair, h, multiplier)] = records
                    count_cache[(pair, h, multiplier)] = (skipped_dates, ignored_dates)

        for view, start, end in active_views:
            lines += ["", f"VIEW: {view} — signal dates {start.date()} through {end.date()}"]
            for pair, (a, b, units) in PAIRS_CONFIG.items():
                lines += ["", f"PAIR: {pair}"]
                for h in (3, 1, 5):
                    for multiplier in (1, 5, 20):
                        full_records = scenario_cache[(pair, h, multiplier)]
                        records = (full_records if view.startswith("COMBINED") else
                                   partition_by_entry_date(full_records, start, end))
                        skipped_dates, ignored_dates = count_cache[(pair, h, multiplier)]
                        skipped = sum(start <= d <= end for d in skipped_dates)
                        ignored = sum(start <= d <= end for d in ignored_dates)
                        all_trades.extend([{**{k: v for k, v in r.items() if k not in ("orders", "turnovers", "fees_by_model")},
                                            "view": view, "brokerage_model": model.name, "slippage_bps": slip,
                                            "fees": r["fees_by_model"][model.name],
                                            "slippage": sum(costs.slippage_cost(t, slip) for t in r["turnovers"]),
                                            "net": r["gross"] - r["fees_by_model"][model.name] - sum(costs.slippage_cost(t, slip) for t in r["turnovers"])}
                                           for r in records for model in cfg.brokerage_models for slip in cfg.slippage_bps_grid])
                        lines.append(f"h={h}, size={multiplier}: trades={len(records)}, skipped={skipped}, ignored overlaps={ignored}")
                        lines.append("model | slippage_bps | gross | fees | net | mean_net | median_net | win_rate | fees_%_notional | max_drawdown | worst | breakeven_bps")
                        for model in cfg.brokerage_models:
                            for slip in cfg.slippage_bps_grid:
                                m = _metrics(records, model.name, slip)
                                lines.append(f"{model.name} | {slip:g} | {_fmt(m['gross'])} | {_fmt(m['fees'])} | {_fmt(m['net'])} | {_fmt(m['mean'])} | {_fmt(m['median'])} | {_fmt(m['win_rate'])} | {_fmt(m['fees_pct_notional'])} | {_fmt(m['max_drawdown'])} | {_fmt(m['worst'])} | {_fmt(m['breakeven_bps'])}")
                        lines.append("net side-by-side by slippage (brokerage models are columns):")
                        lines.append("slippage_bps | " + " | ".join(m.name for m in cfg.brokerage_models))
                        for slip in cfg.slippage_bps_grid:
                            side_nets = [_fmt(_metrics(records, m.name, slip)["net"]) for m in cfg.brokerage_models]
                            lines.append(f"{slip:g} | " + " | ".join(side_nets))
                        if h == 3 and multiplier == 1:
                            lines.append("BREAKEVEN SLIPPAGE (bps) — h=3, size=1; (gross - fees) / total execution leg notional:")
                            for model in cfg.brokerage_models:
                                m = _metrics(records, model.name, 0)
                                lines.append(f"{model.name}: {_fmt(m['breakeven_bps'])}")
                            # Per expiry and placebo diagnostics use zerodha_style at 0 bps.
                            lines.append("per expiry (zerodha_style, 0 bps): expiry | n | gross | fees | net")
                            for expiry in sorted({r["expiry"] for r in records}):
                                subset = [r for r in records if r["expiry"] == expiry]
                                m = _metrics(subset, "zerodha_style", 0)
                                lines.append(f"{expiry.date()} | {m['trades']} | {_fmt(m['gross'])} | {_fmt(m['fees'])} | {_fmt(m['net'])}")
                            actual = _metrics(records, "zerodha_style", 0)["net"]
                            lines.append("PLACEBO (zerodha_style, 0 bps; same trade dates and sizing):")
                            opposite = []
                            for r in records:
                                alt_orders = [("SELL" if side == "BUY" else "BUY", price, quantity)
                                              for side, price, quantity in r["orders"]]
                                alt_fees = {model.name: sum(costs.order_fees(cfg, model, side, price * quantity)["total"]
                                                            for side, price, quantity in alt_orders)
                                            for model in cfg.brokerage_models}
                                opposite.append({**r, "gross": opposite_direction_gross(r["gross"]), "fees_by_model": alt_fees})
                            om = _metrics(opposite, "zerodha_style", 0)
                            lines.append(f"placebo opposite direction: trades={len(opposite)}, gross={_fmt(om['gross'])}, net={_fmt(om['net'])}")
                            if records:
                                rng = np.random.default_rng(12345)
                                greater = 0
                                for _ in range(5000):
                                    rand = []
                                    for r in records:
                                        direction = int(rng.choice([-1, 1]))
                                        alt_orders = (r["orders"] if direction == 1 else
                                                      [("SELL" if side == "BUY" else "BUY", price, quantity)
                                                       for side, price, quantity in r["orders"]])
                                        alt_fees = {model.name: sum(costs.order_fees(cfg, model, side, price * quantity)["total"]
                                                                    for side, price, quantity in alt_orders)
                                                    for model in cfg.brokerage_models}
                                        rr = {**r, "gross": direction * r["gross"], "fees_by_model": alt_fees}
                                        rand.append(rr)
                                    greater += _metrics(rand, "zerodha_style", 0)["net"] >= actual
                                lines.append(f"placebo random direction: 5000 draws, seed=12345, fraction total net >= actual={greater/5000:.6f}")
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        trades_path.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(all_trades).to_parquet(trades_path, index=False)
        if emit:
            print("\n".join(lines))
            print(f"Saved {len(all_trades)} trade/model/slippage rows -> {trades_path}")
            print(f"Saved Stage 4b report -> {report_path}")
        return 0, f"research-only report written: {report_path}"
    except (OSError, ValueError, KeyError, TypeError, AssertionError) as exc:
        message = f"Stage 4b failed: {exc}"
        print(message)
        return 1, message


def main(argv: list[str] | None = None) -> int:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--costs", type=Path, default=costs.CONFIG)
    args = parser.parse_args(argv)
    code, _ = run_backtest(costs_path=args.costs)
    return code


if __name__ == "__main__":
    sys.exit(main())
