from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from pipeline import diagnostics, signals


def event_frame(values, flags=None, dates=None, expiry="2026-12-31", pair="GOLDPETAL/GOLDTEN"):
    dates = pd.DatetimeIndex(dates if dates is not None else pd.date_range("2026-10-01", periods=len(values), freq="B"))
    flags = flags if flags is not None else [0] * len(values)
    return pd.DataFrame({
        "trade_date": dates, "pair": pair, "expiry": pd.Timestamp(expiry),
        "days_to_expiry": [(pd.Timestamp(expiry) - d).days for d in dates],
        "R": values, "z": [float(x) for x in flags], "flag": flags,
        "status": "ok", "eval_dR_1": np.nan, "eval_dR_3": np.nan, "eval_dR_5": np.nan,
    })


def test_signed_change_convention():
    assert diagnostics.signed_change(1, 1.0, 0.8) == pytest.approx(0.2)
    assert diagnostics.signed_change(-1, 1.0, 1.2) == pytest.approx(0.2)
    assert diagnostics.signed_change(1, 1.0, 1.2) == pytest.approx(-0.2)


def test_executable_entry_uses_next_session_not_signal_day():
    frame = event_frame([1.0, 2.0, 4.0, 8.0])
    start = frame.iloc[0].copy()
    start["flag"] = 1
    calendar = pd.DatetimeIndex(frame.trade_date)
    lookup = diagnostics._series_lookup(frame)
    optimistic, _, entry_a, exit_a = diagnostics.event_change(frame, start, calendar, lookup, 1, "optimistic")
    executable, _, entry_b, exit_b = diagnostics.event_change(frame, start, calendar, lookup, 1, "executable")
    assert entry_a == frame.trade_date.iloc[0] and exit_a == frame.trade_date.iloc[1]
    assert entry_b == frame.trade_date.iloc[1] and exit_b == frame.trade_date.iloc[2]
    assert optimistic == -1.0
    assert executable == -2.0


def test_only_first_flagged_day_of_an_episode_is_used():
    dates = pd.date_range("2026-10-01", periods=6, freq="B")
    frame = event_frame([1, 2, 3, 4, 5, 6], flags=[1, 1, 0, -1, -1, -1], dates=dates)
    eps = signals.flagged_episodes(frame, pd.DatetimeIndex(dates))
    assert [len(ep) for ep in eps] == [2, 3]
    starts = diagnostics._episodes(frame, pd.DatetimeIndex(dates),
                                   pd.Timestamp("2026-10-01"), pd.Timestamp("2026-11-30"))["GOLDPETAL/GOLDTEN"]
    assert [x["start"].trade_date for x in starts] == [dates[0], dates[3]]


def test_leave_one_expiry_out_removes_each_expiry_rows():
    values = pd.DataFrame({"expiry": pd.to_datetime(["2026-10-30", "2026-10-30", "2026-11-30"]),
                           "b_h3": [1.0, 3.0, 5.0]})
    assert diagnostics.leave_one_expiry_out(values) == [5.0, 2.0]


def test_three_period_views_include_september_and_exclude_future_dates():
    sep = pd.date_range("2026-09-01", periods=3, freq="B")
    oct_dates = pd.date_range("2026-10-01", periods=4, freq="B")
    future = pd.date_range("2026-12-01", periods=2, freq="B")
    rows = []
    for pair in diagnostics.EXPECTED_PAIRS:
        rows.append(event_frame([0.1, 0.2, 0.3], dates=sep, pair=pair))
        rows.append(event_frame([0.4, 0.5, 0.6, 0.7], dates=oct_dates, pair=pair))
        rows.append(event_frame([0.8, 0.9], dates=future, pair=pair))
    report = diagnostics.build_report(pd.concat(rows, ignore_index=True))
    assert "VIEW: COMBINED (HEADLINE)" in report
    assert "VIEW: SEPTEMBER" in report
    assert "VIEW: OCTOBER-NOVEMBER" in report
    assert "2026-09-01" in report
    assert "2026-10-01" in report
    assert "2026-12-" not in report


def test_sign_permutation_is_reproducible_with_registered_seed():
    changes = np.array([0.1, -0.2, 0.3, 0.4])
    flags = np.array([1, -1, 1, -1])
    first = diagnostics.permutation_fraction(changes, flags, repetitions=5000, seed=12345)
    second = diagnostics.permutation_fraction(changes, flags, repetitions=5000, seed=12345)
    assert first == second


def test_dose_response_uses_sign_of_z_even_when_stage3_flag_is_zero():
    dates = pd.date_range("2026-10-01", periods=6, freq="B")
    rows = []
    for pair in diagnostics.EXPECTED_PAIRS:
        frame = event_frame([1, 2, 3, 4, 5, 6], flags=[0.5] * 6, dates=dates, pair=pair)
        frame["flag"] = 0
        rows.append(frame)
    data = pd.concat(rows, ignore_index=True)
    calendar = pd.DatetimeIndex(dates)
    lookup = diagnostics._series_lookup(data)
    table = diagnostics._dose_response(data, calendar, lookup,
                                       pd.Timestamp("2026-10-01"), pd.Timestamp("2026-11-30"))[diagnostics.EXPECTED_PAIRS[0]]
    assert table[0]["mean"] == -3.0
