import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from pipeline import diagnostics, export_site, lifecycle, paths, quality, run_record, verify_run


def _autopsy_frame():
    dates = pd.bdate_range("2026-11-02", periods=8)
    rows = []
    values = [1.0, 2.0, 3.0, 3.0, 4.0, 5.0, 6.0, 7.0]
    flags = [1, 1, 0, 0, 0, 0, 0, 0]
    for day, value, flag in zip(dates, values, flags):
        rows.append({"trade_date": day, "pair": "A/B", "expiry": pd.Timestamp("2026-12-31"),
                     "days_to_expiry": 59, "R": value, "rolling_mean": 0.5,
                     "rolling_std": 0.25, "n_history": 10, "z": 2.2 if flag else 0.0,
                     "flag": flag, "status": "ok", "traded_grams_a": 1000,
                     "traded_grams_b": 1200, "eval_dR_1": 0.5,
                     "eval_dR_3": 1.5, "eval_dR_5": 3.0})
    return pd.DataFrame(rows), pd.DatetimeIndex(dates)


def test_autopsy_sign_convention_and_episode_first_day_only():
    frame, calendar = _autopsy_frame()
    assert diagnostics.signed_change(-1, 2.0, 3.0) == 1.0
    records = export_site.autopsy_records(frame, calendar, 20)
    assert len(records) == 1
    assert records[0]["start_date"] == calendar[0]
    assert records[0]["optimistic_h1"] == -0.5
    assert records[0]["executable_h1"] == -1.0  # enters at t+1 (R=2), exits at t+2 (R=3)


def test_autopsy_check_values_match_hand_computed_fixture():
    frame, calendar = _autopsy_frame()
    records = export_site.autopsy_records(frame, calendar, 20)
    assert records[0]["checks"] == [
        {"code": "liquidity_ok", "value": True},
        {"code": "outside_delivery_window", "value": True},
        {"code": "days_to_expiry_at_least_8", "value": True},
        {"code": "next_session_entry_available", "value": True},
    ]


def test_json_is_deterministic_finite_and_versioned(tmp_path):
    payload = {"generated_from_run": "abc", "values": [np.float64(1.0), np.nan, np.inf]}
    export_site._write_json(tmp_path, "sample.json", payload)
    first = (tmp_path / "sample.json").read_bytes()
    data = json.loads(first)
    assert data["schema_version"] == 1
    assert data["values"] == [1.0, None, None]
    export_site._write_json(tmp_path, "sample.json", payload)
    assert (tmp_path / "sample.json").read_bytes() == first
    export_site._schema(tmp_path)
    assert "sample.json" in (tmp_path / "SCHEMA.md").read_text(encoding="utf-8")
    assert b"NaN" not in first and b"Infinity" not in first


def test_two_synthetic_bundle_exports_have_identical_bytes(tmp_path):
    payloads = {
        "meta.json": {"generated_from_run": "fixture-hash", "period_end": "2026-11-30"},
        "pairs/A_B.json": {"generated_from_run": "fixture-hash", "R": [0.1, None]},
    }
    export_site.write_json_bundle(tmp_path, payloads)
    first = {p.relative_to(tmp_path).as_posix(): p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    export_site.write_json_bundle(tmp_path, payloads)
    second = {p.relative_to(tmp_path).as_posix(): p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    assert first == second
    for filename, raw in first.items():
        if filename.endswith(".json"):
            data = json.loads(raw)
            assert data["schema_version"] == 1
            assert data["generated_from_run"] == "fixture-hash"


def test_public_export_prohibits_raw_price_and_open_interest_keys(tmp_path):
    export_site._write_json(tmp_path, "meta.json", {"generated_from_run": "abc", "as_of": "2026-11-30"})
    export_site._write_json(tmp_path, "final_test.json", {"generated_from_run": "abc", "sealed_sessions": 1,
                                                            "flagged_episodes": 0, "trades": 0})
    export_site._validate_public(tmp_path)
    export_site._write_json(tmp_path, "bad.json", {"generated_from_run": "abc", "close": 100})
    with pytest.raises(ValueError, match="prohibited field"):
        export_site._validate_public(tmp_path)


def test_edge_survival_retains_every_backtest_cell(tmp_path):
    summaries = []
    for view_i, view in enumerate(("COMBINED (HEADLINE)", "SEPTEMBER", "OCTOBER-NOVEMBER")):
        for pair_i, pair in enumerate(("GOLDPETAL/GOLDTEN", "GOLDGUINEA/GOLDTEN")):
            for horizon in (1, 3, 5):
                for size in (1, 5, 20):
                    for model_i, model in enumerate(("flat_20", "zerodha_style", "upstox_style", "ats_style")):
                        for slip_i, slip in enumerate((0, 2, 5, 10)):
                            index = len(summaries)
                            summaries.append({"view": view, "pair": pair, "horizon": horizon, "size": size,
                                "brokerage_model": model, "slippage_bps": slip, "trades": index + 1,
                                "gross": index + 0.1, "fees": index + 0.2, "net": index - 0.1,
                                "breakeven_bps": index + 0.3})
    entries = export_site._edge_survival(tmp_path, "fixture", {"summaries": summaries})
    assert len(entries) == len(summaries)
    edge_data = json.loads((tmp_path / "edge_survival.json").read_text(encoding="utf-8"))
    cells = {(x["view"], x["pair"], x["horizon"], x["size"], x["brokerage_model"], x["slippage_bps"]): x
             for x in entries}
    assert len(cells) == len(summaries)
    for row in summaries:
        cell = cells[(row["view"], row["pair"], row["horizon"], row["size"],
                      row["brokerage_model"], row["slippage_bps"])]
        for field in ("gross", "fees", "net", "breakeven_bps"):
            assert cell[field] == row[field]
        per_size_key = (f"{row['pair']}|{row['view']}|{row['horizon']}|"
                        f"{row['brokerage_model']}|{row['slippage_bps']}")
        sized = edge_data["per_size"][per_size_key][str(row["size"])]
        for field in ("gross", "fees", "net", "breakeven_bps"):
            assert sized[field] == row[field]


def test_findings_use_primary_backtest_cells_and_verified_headlines(tmp_path):
    expected = {
        "GOLDPETAL/GOLDTEN": (21, 662.0, 3018.7989, -2356.7989),
        "GOLDGUINEA/GOLDTEN": (23, 3596.0, 6767.7239, -3171.7239),
    }
    summaries = [{"pair": pair, "view": "COMBINED (HEADLINE)", "horizon": 3, "size": 1,
        "brokerage_model": "zerodha_style", "slippage_bps": 0, "trades": trades,
        "gross": gross, "fees": fees, "net": net}
        for pair, (trades, gross, fees, net) in expected.items()]
    # Distractor rows prove the selection includes the registered horizon.
    summaries.insert(0, {**summaries[0], "horizon": 1, "trades": 31, "gross": -1410.0,
                         "fees": 4469.0809, "net": -5879.0809})
    export_site._findings(tmp_path, "fixture", {"summaries": summaries}, [],
                          {"variant_2_gate": ["Overall: FAIL"]})
    data = json.loads((tmp_path / "findings.json").read_text(encoding="utf-8"))
    actual = {row["pair"]: row for row in data["headline_template"]}
    assert set(actual) == set(expected)
    for pair, (trades, gross, fees, net) in expected.items():
        row = actual[pair]
        assert row["config"] == {"view": "COMBINED (HEADLINE)", "horizon": 3, "size": 1,
                                  "model": "zerodha_style", "slippage_bps": 0}
        assert row["trades"] == trades
        assert row["gross"] == pytest.approx(gross, abs=1e-4)
        assert row["fees"] == pytest.approx(fees, abs=1e-4)
        assert row["net"] == pytest.approx(net, abs=1e-4)
        assert row["gross_per_trade"] == pytest.approx(gross / trades)
        assert row["fees_per_trade"] == pytest.approx(fees / trades)
        assert row["net_per_trade"] == pytest.approx(net / trades)
    assert data["variant_2_gate"] == "FAIL"
    assert data["search_status"] == "stopped"
    assert "stopped_search_statement" not in data


def test_public_export_rejects_absolute_paths_in_any_json(tmp_path):
    export_site._write_json(tmp_path, "meta.json", {"generated_from_run": "abc"})
    export_site._write_json(tmp_path, "nested/final_test.json", {"generated_from_run": "abc",
        "sealed_sessions": 1, "flagged_episodes": 0, "trades": 0,
        "process_note": "C:\\private\\report.txt"})
    with pytest.raises(ValueError, match="absolute filesystem path"):
        export_site._validate_public(tmp_path)


def test_public_step_statuses_strip_absolute_paths():
    statuses = export_site._public_step_statuses([{"step": "build", "status": "PASS",
        "reason": "exit code 0; output C:\\Users\\me\\project\\data\\out.parquet"}])
    assert statuses == [{"step": "build", "status": "PASS", "reason": "exit code 0; output"}]
    assert not any("\\" in value for value in statuses[0].values())


def test_final_test_export_parser_retains_counts_only():
    source = ("Sealed sessions: 4 (2026-12-01 through 2026-12-04).\n"
              "RECONCILIATION: 2 sealed dates; overall PARTIAL.\n"
              "Flagged sealed episodes: 1.\ntrade: close=12345.67 net=987.6\n"
              "h=3: trades=2, skipped=0, ignored overlaps=1\n")
    result = export_site.extract_final_test_counts(source)
    assert result["sealed_sessions"] == 4
    assert result["flagged_episodes"] == 1
    assert result["trades"] == 2
    assert result["reconciliation"] == "PARTIAL"
    serialized = json.dumps(result)
    assert "2026-12-01" not in serialized
    assert "12345.67" not in serialized
    assert "987.6" not in serialized


def test_quality_inventory_hashes_development_only_and_sealed_is_count_only(tmp_path):
    dev = tmp_path / "BhavCopyDateWise_30112026.xls"
    sealed = tmp_path / "BhavCopyDateWise_01122026.xls"
    dev.write_bytes(b"development")
    sealed.write_bytes(b"SEALED PRICE SECRET")
    first = quality.inventory_bhavcopies([dev, sealed])
    sealed.write_bytes(b"different secret values")
    second = quality.inventory_bhavcopies([dev, sealed])
    assert first == second
    assert first["sealed_bhavcopy_count"] == 1
    assert len(first["development_bhavcopies"]) == 1
    assert "secret" not in json.dumps(first).casefold()


def test_lifecycle_synthetic_session_fields_and_summary():
    dates = pd.to_datetime(["2026-11-25", "2026-11-26", "2026-11-27", "2026-11-30"])
    frame = pd.DataFrame({"trade_date": dates, "symbol": "GOLDPETAL",
        "expiry": pd.Timestamp("2026-11-30"), "traded": [True, False, True, True],
        "fine_price_per_gram": [100.0, 100.0, 101.0, 102.0],
        "volume_lots": [2, 0, 4, 1], "oi_lots": [10, 11, 12, 13]})
    panel, summary = lifecycle.build_lifecycle(frame, pd.DatetimeIndex(dates))
    item = summary["contracts"][0]
    assert len(panel) == 4
    assert bool(panel.loc[panel.trade_date.eq(dates[1]), "in_delivery_window"].iloc[0])
    assert bool(panel.loc[panel.trade_date.eq(dates[1]), "ghost"].iloc[0])
    assert panel.sessions_to_expiry.tolist() == [3, 2, 1, 0]
    assert item["first_traded_session"] == "2026-11-25"
    assert item["last_traded_session"] == "2026-11-30"
    assert item["traded_session_count"] == 3
    assert item["peak_oi_date"] == "2026-11-30"
    assert item["median_traded_grams_by_days_to_expiry"]["0-7"] == 2.0


def test_verify_run_matches_then_reports_modified_input(tmp_path, monkeypatch, capsys):
    input_copy = tmp_path / "bhavcopy.xls"
    input_copy.write_bytes(b"unchanged")
    expected = {"bhavcopies": {"copy": run_record.sha256(input_copy)},
                "reference": {}, "configs": {}}
    record_path = tmp_path / "run_record.json"
    record_path.write_text(json.dumps({"input_hashes": expected}), encoding="utf-8")
    monkeypatch.setattr(run_record, "OUTPUT", record_path)
    monkeypatch.setattr(run_record, "collect_inputs", lambda _ref=None: {
        "bhavcopies": {"copy": run_record.sha256(input_copy)}, "reference": {}, "configs": {}})
    assert verify_run.main() == 0
    assert capsys.readouterr().out.strip() == "MATCH"
    input_copy.write_bytes(b"modified copy")
    assert verify_run.main() == 1
    output = capsys.readouterr().out
    assert "MISMATCH" in output and "bhavcopies: copy" in output


@pytest.mark.parametrize("market_date_field", ["trade_date", "signal_date", "entry_date", "exit_date"])
def test_public_date_cutoff_checks_market_dates_but_allows_metadata_and_final_test_counts(tmp_path, market_date_field):
    export_site._write_json(tmp_path, "meta.json", {"generated_from_run": "abc", "period_end": "2026-11-30",
                                                       "costs_retrieved": "2026-12-13"})
    export_site._write_json(tmp_path, "final_test.json", {"generated_from_run": "abc", "sealed_sessions": 4,
                                                            "flagged_episodes": 1, "trades": 0})
    export_site._validate_public(tmp_path)
    export_site._write_json(tmp_path, "bad.json", {"generated_from_run": "abc", market_date_field: "2026-12-01"})
    with pytest.raises(ValueError, match="post-cutoff market-data date"):
        export_site._validate_public(tmp_path)
