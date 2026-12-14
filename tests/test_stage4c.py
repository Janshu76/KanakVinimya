import numpy as np
import pandas as pd
import re

from pipeline import cross_expiry, noise_stationarity


def _pair_rows(dates, expiries, values=None):
    rows = []
    values = values or {}
    for expiry in expiries:
        for i, date in enumerate(dates):
            rows.append({
                "trade_date": date, "symbol_a": "GOLDPETAL", "symbol_b": "GOLDTEN",
                "expiry_a": expiry, "expiry_b": expiry,
                "relative_spread": values.get((expiry, date), float(i) / 10000),
                "volume_lots_a": 200, "volume_lots_b": 30,
                "oi_lots_a": 1, "oi_lots_b": 1,
                "in_delivery_window": False,
            })
    return pd.DataFrame(rows)


def test_lag1_autocorrelation_of_noise_plus_level_is_negative():
    rng = np.random.default_rng(8)
    noise = rng.normal(size=4000)
    values = np.repeat(np.arange(40) * 7.0, 100) + noise
    assert noise_stationarity.lag1_change_autocorrelation(values) < -0.4


def test_ar1_and_adf_recover_stationary_phi():
    rng = np.random.default_rng(42)
    x = np.zeros(5000)
    for i in range(1, len(x)):
        x[i] = .72 * x[i-1] + rng.normal()
    assert abs(noise_stationarity.ar1_coefficient(x) - .72) < .04
    assert np.isfinite(__import__("statsmodels.tsa.stattools", fromlist=["adfuller"]).adfuller(
        x, regression="c", autolag="AIC", result_object=False)[1])


def test_residual_excludes_own_expiry_and_is_same_day_only():
    dates = pd.to_datetime(["2026-09-01", "2026-09-02"])
    expiries = pd.to_datetime(["2026-10-05", "2026-11-05", "2026-12-05"])
    vals = {(expiries[0], dates[0]): 10., (expiries[1], dates[0]): 2., (expiries[2], dates[0]): 4.,
            (expiries[0], dates[1]): 11., (expiries[1], dates[1]): 3., (expiries[2], dates[1]): 5.}
    panel = cross_expiry.residual_panel(_pair_rows(dates, expiries, vals))
    own = panel[(panel.expiry == expiries[0]) & (panel.trade_date == dates[0])].iloc[0]
    assert own.peer_median == 3
    assert own.residual_R == 7
    vals[(expiries[1], dates[1])] = 10000.
    changed = cross_expiry.residual_panel(_pair_rows(dates, expiries, vals))
    still = changed[(changed.expiry == expiries[0]) & (changed.trade_date == dates[0])].iloc[0]
    assert still.residual_R == own.residual_R


def test_fewer_than_two_peers_is_nan():
    date = pd.Timestamp("2026-09-01")
    exps = pd.to_datetime(["2026-10-05", "2026-11-05"])
    panel = cross_expiry.residual_panel(_pair_rows([date], exps))
    assert panel.residual_R.isna().all()


def test_trimmed_and_winsorized_means_known_vector():
    x = [0, 1, 2, 3, 4, 100]
    assert noise_stationarity.trimmed_mean(x, .2) == 2.5
    assert noise_stationarity.winsorized_mean(x, .25, .75) == 2.5


def test_decision_rule_logic():
    good = {"a": .0006, "b": .0007}
    assert cross_expiry.decision_rule_pass(good, good, {"a": .1, "b": .08})
    assert not cross_expiry.decision_rule_pass(good, {"a": .0004, "b": .0007}, {"a": .1, "b": .08})
    assert not cross_expiry.decision_rule_pass(good, good, {"a": .11, "b": .08})


def test_september_included_and_post_cutoff_never_reported():
    dates = pd.date_range("2026-09-01", periods=3, freq="D")
    exps = pd.to_datetime(["2026-10-05", "2026-11-05", "2026-12-05"])
    panel = _pair_rows(list(dates) + [pd.Timestamp("2026-12-01")], exps)
    report = noise_stationarity.build_noise_report(panel)
    assert "VIEW: SEPTEMBER" in report
    import re
    dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", report)
    assert all(pd.Timestamp(date) <= pd.Timestamp("2026-11-30") for date in dates)
    residual = cross_expiry.build_residual_signals(panel)
    assert residual.trade_date.max() <= pd.Timestamp("2026-11-30")
    full_report = cross_expiry.build_cross_expiry_report(residual, residual)
    full_dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", full_report)
    assert all(pd.Timestamp(date) <= pd.Timestamp("2026-11-30") for date in full_dates)


def test_every_numeric_column_in_stage4c_report_parses_or_is_na():
    dates = pd.date_range("2026-09-01", periods=24, freq="B")
    expiries = pd.to_datetime(["2026-10-30", "2026-11-30", "2026-12-31"])
    pairs = _pair_rows(dates, expiries)
    residual = cross_expiry.build_residual_signals(pairs)
    report = cross_expiry.build_cross_expiry_report(residual, residual)
    cross_expiry.validate_report_numeric_columns(report)

    summary = next(line for line in report.splitlines()
                   if line.startswith("executable | 3 |"))
    cells = summary.split(" | ")
    cells[5] = "0.000? nope"  # distinct_expiries is a numeric cell, never free text.
    corrupted = report.replace(summary, " | ".join(cells), 1)
    import pytest
    with pytest.raises(ValueError, match="column 'distinct_expiries'"):
        cross_expiry.validate_report_numeric_columns(corrupted)
    full_report = cross_expiry.build_cross_expiry_report(residual, residual)
    full_dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", full_report)
    assert all(pd.Timestamp(date) <= pd.Timestamp("2026-11-30") for date in full_dates)
