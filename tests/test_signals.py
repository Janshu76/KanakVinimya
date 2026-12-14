from __future__ import annotations

import pandas as pd
import pytest

from pipeline import signals


def observations(values, *, expiry="2026-12-31", dates=None, grams_a=None,
                 delivery=None, traded_a=None, traded_b=None):
    if dates is None:
        dates = pd.date_range("2026-10-01", periods=len(values), freq="B")
    n = len(values)
    return pd.DataFrame({
        "trade_date": dates,
        "pair": "GOLDPETAL/GOLDTEN",
        "expiry": pd.Timestamp(expiry),
        "days_to_expiry": [(pd.Timestamp(expiry) - pd.Timestamp(d)).days for d in dates],
        "R": values,
        "in_delivery_window": delivery or [False] * n,
        "traded_a": traded_a or [True] * n,
        "traded_b": traded_b or [True] * n,
        "traded_grams_a": grams_a or [100.0] * n,
        "traded_grams_b": [100.0] * n,
        "volume_lots_a": [100.0] * n,
        "volume_lots_b": [10.0] * n,
        "oi_lots_a": [1.0] * n,
        "oi_lots_b": [2.0] * n,
    })


def test_exact_z_uses_prior_observations_only():
    data = observations([1.0, 2.0, 3.0, 4.0])
    result = signals.compute_signals(data, window=3, min_history=3, z_threshold=2)
    row = result.iloc[3]
    expected_mean = 2.0
    assert row.n_history == 3
    assert row.rolling_mean == pytest.approx(expected_mean)
    assert row.rolling_std == pytest.approx(1.0)
    assert row.z == pytest.approx(2.0)
    assert row.flag == 1


def test_no_lookahead_when_future_rows_change_or_are_deleted():
    base = observations([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 100])
    original = signals.compute_signals(base, window=10, min_history=10)
    changed = base.copy()
    changed.loc[11, "R"] = -10000
    altered = signals.compute_signals(changed, window=10, min_history=10)
    pd.testing.assert_series_equal(original.loc[10, ["z", "flag"]], altered.loc[10, ["z", "flag"]])
    truncated = signals.compute_signals(base.iloc[:11].copy(), window=10, min_history=10)
    pd.testing.assert_series_equal(original.loc[10, ["z", "flag"]], truncated.loc[10, ["z", "flag"]])


def test_series_windows_never_mix_expiries():
    a = observations(list(range(1, 12)), expiry="2026-12-31")
    b = observations([100] * 11, expiry="2027-01-31", dates=a.trade_date)
    result = signals.compute_signals(pd.concat([a, b], ignore_index=True), window=10, min_history=10)
    assert set(result.loc[result.expiry.eq(pd.Timestamp("2027-01-31")), "n_history"]) == set(range(11))
    assert result.loc[(result.expiry.eq(pd.Timestamp("2027-01-31"))) & result.trade_date.eq(a.trade_date.iloc[-1]), "status"].iloc[0] == "zero_std"


def test_delivery_and_thin_rows_are_excluded_from_history():
    data = observations([1, 500, 2, 3], delivery=[False, True, False, False], grams_a=[100, 100, 20, 100])
    result = signals.compute_signals(data, window=3, min_history=2, min_traded_grams=100)
    assert result.status.tolist() == ["insufficient_history", "delivery_window", "thin_leg", "insufficient_history"]
    assert result.n_history.tolist() == [0, 1, 1, 1]
    assert result.flag.isna().all()


def test_minimum_history_and_zero_std_statuses():
    too_short = signals.compute_signals(observations([1, 2]), window=2, min_history=2)
    assert too_short.status.tolist() == ["insufficient_history", "insufficient_history"]
    constant = signals.compute_signals(observations([1] * 12), window=10, min_history=10)
    assert constant.iloc[-1].status == "zero_std"
    assert pd.isna(constant.iloc[-1].z) and pd.isna(constant.iloc[-1].flag)


def test_eval_columns_do_not_affect_signal_columns():
    data = observations(list(range(1, 13)))
    first = signals.compute_signals(data, window=10, min_history=10)
    data["eval_dR_1"] = 999999
    data["eval_dR_3"] = float("nan")
    second = signals.compute_signals(data, window=10, min_history=10)
    columns = ["rolling_mean", "rolling_std", "n_history", "z", "flag", "status"]
    pd.testing.assert_frame_equal(first[columns], second[columns])


def test_default_period_and_future_seal_behavior(tmp_path):
    dates = pd.DatetimeIndex([*pd.date_range("2026-09-01", periods=20, freq="B"),
                              *pd.date_range("2026-11-26", periods=6, freq="B")])
    calendar = pd.DatetimeIndex(dates)
    normalized_rows = []
    for i, date in enumerate(dates):
        normalized_rows.extend([
            {"trade_date": date, "symbol": "GOLDPETAL", "expiry": pd.Timestamp("2026-12-31"),
             "traded": True, "fine_price_per_gram": 110 + i, "volume_lots": 100.0,
             "oi_lots": 1.0},
            {"trade_date": date, "symbol": "GOLDTEN", "expiry": pd.Timestamp("2026-12-31"),
             "traded": True, "fine_price_per_gram": 100.0, "volume_lots": 10.0,
             "oi_lots": 2.0},
        ])
    normalized = pd.DataFrame(normalized_rows)
    pairs = pd.DataFrame({
        "trade_date": dates, "symbol_a": "GOLDPETAL", "symbol_b": "GOLDTEN",
        "expiry_a": pd.Timestamp("2026-12-31"), "expiry_b": pd.Timestamp("2026-12-31"),
        "relative_spread": [((110 + i) - 100) / 100 for i in range(len(dates))],
        "cross_family": False,
    })
    normalized_path, pair_path = tmp_path / "normalized.parquet", tmp_path / "pairs.parquet"
    normalized.to_parquet(normalized_path, index=False)
    pairs.to_parquet(pair_path, index=False)
    contracts = tmp_path / "contracts.yaml"
    contracts.write_text(
        "contracts:\n  GOLDPETAL: {lot_grams: 1, quote_grams: 1, purity: 0.999, verified: true}\n"
        "  GOLDTEN: {lot_grams: 1, quote_grams: 1, purity: 0.999, verified: true}\n", encoding="utf-8")
    config = tmp_path / "stage3.yaml"
    config.write_text(
        "pairs:\n  - name: GOLDPETAL/GOLDTEN\n    symbol_a: GOLDPETAL\n    symbol_b: GOLDTEN\n"
        "window: 10\nmin_history: 10\nz_threshold: 2\nmin_traded_grams: 1\n"
        "evaluation_horizons: [1, 3, 5]\nsealed_period: {start: '2026-12-01', end: '2099-12-31'}\n"
        "development_period: {start: '2026-09-01', end: '2026-11-30'}\n", encoding="utf-8")
    output, report_path, marker = (tmp_path / "signals.parquet", tmp_path / "report.txt",
                                   tmp_path / "final_test_done.txt")
    rc, _ = signals.run_stage3(normalized_path, pair_path, config, contracts, output,
                               report_path, marker, calendar=calendar)
    assert rc == 0
    default_report = report_path.read_text(encoding="utf-8")
    saved_default = pd.read_parquet(output)
    assert "Date range: 2026-09-01 to 2026-11-30" in default_report
    sep_mask = pd.to_datetime(saved_default.trade_date).dt.month.eq(9)
    assert saved_default.loc[sep_mask, ["eval_dR_1", "eval_dR_3", "eval_dR_5"]].notna().any().any()
    future_mask = pd.to_datetime(saved_default.trade_date).gt(pd.Timestamp("2026-11-30"))
    assert saved_default.loc[future_mask, ["eval_dR_1", "eval_dR_3", "eval_dR_5"]].isna().all().all()
    assert not marker.exists()
