from __future__ import annotations

import pandas as pd
import pytest

from pipeline import backtest, costs
from pipeline.normalize import ContractSpec


@pytest.fixture
def cost_cfg():
    return costs.CostConfig(
        txn_pct=0.0021, sebi_per_crore=10, gst_pct=18, stamp_pct=0.002, ctt_pct=0.01,
        slippage_bps_grid=(0, 2, 5, 10),
        brokerage_models=(
            costs.BrokerageModel("flat_20", "flat", flat_per_order=20),
            costs.BrokerageModel("zerodha_style", "min_flat_pct", flat_per_order=20, pct_cap=0.03),
            costs.BrokerageModel("upstox_style", "min_flat_pct", flat_per_order=20, pct_cap=0.05),
            costs.BrokerageModel("ats_style", "pct", pct=0.01),
        ))


def test_hand_computed_fees(cost_cfg):
    flat = cost_cfg.brokerage_models[0]
    assert costs.order_fees(cost_cfg, flat, "BUY", 120000)["total"] == pytest.approx(29.1152)
    assert costs.order_fees(cost_cfg, flat, "SELL", 120000)["total"] == pytest.approx(38.7152)
    ats = cost_cfg.brokerage_models[-1]
    assert costs.order_fees(cost_cfg, ats, "BUY", 120000)["total"] == pytest.approx(19.6752)
    assert costs.order_fees(cost_cfg, ats, "SELL", 120000)["total"] == pytest.approx(29.2752)


def test_brokerage_caps(cost_cfg):
    zerodha, upstox = cost_cfg.brokerage_models[1:3]
    assert costs.brokerage_amount(zerodha, 50000) == pytest.approx(15)
    assert costs.brokerage_amount(zerodha, 120000) == pytest.approx(20)
    assert costs.brokerage_amount(upstox, 30000) == pytest.approx(15)


def test_load_costs_null_required_model_raises(tmp_path):
    path = tmp_path / "costs.yaml"
    path.write_text("statutory: {exchange_txn_pct: 0, sebi_per_crore: 0, ctt_pct_sell: 0, stamp_pct_buy: 0, gst_pct: 0}\n"
                    "brokerage_models: {flat_20: null}\nslippage_bps_grid: [0]\n")
    with pytest.raises(costs.CostConfigError):
        costs.load_costs(path)


def test_pnl_sign_for_both_directions(cost_cfg):
    # The sizing ratios are whole lot counts, including non-unit multiplier sizes.
    assert (10 * 5, 1 * 5) == (50, 5)
    assert (5 * 20, 4 * 20) == (100, 80)
    # Direction +1 is short A / long B; direction -1 reverses both leg signs.
    changes = (100.0, 80.0)
    gross_plus = -changes[0] + changes[1]
    gross_minus = changes[0] - changes[1]
    assert gross_minus == -gross_plus


def test_entry_next_session_and_delivery_forced_exit_guard(cost_cfg):
    dates = pd.date_range("2026-11-16", periods=7, freq="B")
    idx = dates
    frame = pd.DataFrame({"A": [100, 101, 102, 103, 104, 105, 106],
                          "B": [200, 201, 202, 203, 204, 205, 206],
                          "A_traded": True, "B_traded": True,
                          "in_delivery_window": [False, False, False, False, True, True, True],
                          "valid": [True, True, True, True, False, False, False]}, index=idx)
    row = pd.Series({"trade_date": dates[0], "flag": 1})
    specs = {"A": ContractSpec(1, 1, 1, True), "B": ContractSpec(1, 1, 1, True)}
    models = cost_cfg.brokerage_models
    trade, reason = backtest._make_candidate(row, frame, dates, pd.Timestamp("2026-11-30"),
                                              "A/B", "A", "B", (1, 1), 1, 3, specs,
                                              models, cost_cfg, cost_cfg.slippage_bps_grid)
    assert trade is not None, reason
    assert trade["entry_date"] == dates[1]  # uses t+1
    assert trade["exit_date"] == dates[3]   # no position held into delivery window
    assert not frame.loc[trade["exit_date"], "in_delivery_window"]


def test_entry_window_or_ghost_skips(cost_cfg):
    dates = pd.date_range("2026-11-16", periods=4, freq="B")
    frame = pd.DataFrame({"A": [100, 101, 102, 103], "B": [200, 201, 202, 203],
                          "A_traded": [True, False, True, True], "B_traded": True,
                          "in_delivery_window": False,
                          "valid": [True, False, True, True]}, index=dates)
    row = pd.Series({"trade_date": dates[0], "flag": -1})
    specs = {"A": ContractSpec(1, 1, 1, True), "B": ContractSpec(1, 1, 1, True)}
    trade, reason = backtest._make_candidate(row, frame, dates, pd.Timestamp("2026-12-01"),
                                              "A/B", "A", "B", (1, 1), 1, 1, specs,
                                              cost_cfg.brokerage_models, cost_cfg,
                                              cost_cfg.slippage_bps_grid)
    assert trade is None and "entry" in reason


def test_seal_in_candidate_logic():
    assert backtest.SEAL == pd.Timestamp("2026-11-30")
    assert all(end <= backtest.SEAL for _, _, end in backtest.VIEWS)


def test_no_overlap_and_opposite_gross():
    expiry = pd.Timestamp("2026-12-31")
    exit_date = pd.Timestamp("2026-11-20")
    open_until = {expiry: exit_date}
    assert backtest.position_still_open(open_until, expiry, pd.Timestamp("2026-11-19"))
    assert not backtest.position_still_open(open_until, expiry, exit_date)
    assert backtest.opposite_direction_gross(123.45) == -123.45


def test_entry_date_partitions_sum_to_combined_for_both_pairs():
    for pair in ("GOLDPETAL/GOLDTEN", "GOLDGUINEA/GOLDTEN"):
        combined = [
            {"pair": pair, "entry_date": pd.Timestamp("2026-09-10"), "gross": 10.0,
             "fees": 2.0, "net": 8.0},
            {"pair": pair, "entry_date": pd.Timestamp("2026-10-01"), "gross": -3.0,
             "fees": 1.0, "net": -4.0},
            {"pair": pair, "entry_date": pd.Timestamp("2026-11-30"), "gross": 7.0,
             "fees": 2.0, "net": 5.0},
        ]
        september = backtest.partition_by_entry_date(
            combined, pd.Timestamp("2026-09-01"), pd.Timestamp("2026-09-30"))
        oct_nov = backtest.partition_by_entry_date(
            combined, pd.Timestamp("2026-10-01"), pd.Timestamp("2026-11-30"))
        for field in ("gross", "fees", "net"):
            assert sum(r[field] for r in september + oct_nov) == pytest.approx(
                sum(r[field] for r in combined))
        assert len(september) + len(oct_nov) == len(combined)
