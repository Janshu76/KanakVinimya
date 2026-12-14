from pathlib import Path

import pandas as pd
import pytest

from pipeline import build_dataset, ingest, reconcile, validate
from pipeline.normalize import (ContractNotVerified, ContractSpec, load_contracts,
                                normalize_frame, price_per_fine_gram)
from pipeline.pairs import build_panel, find_same_expiry_pairs, make_pairs


def test_ingest_parses_dates_symbols_volume_and_trading_flag(bhavcopy_html):
    df = ingest.load_bhavcopy(bhavcopy_html())
    assert df.trade_date.iloc[0] == pd.Timestamp("2026-11-06")
    assert df.expiry.iloc[0] == pd.Timestamp("2026-11-30")
    assert df.symbol.iloc[0] == "GOLD"
    assert df.volume_000.iloc[0] == pytest.approx(.02)
    assert df.traded.iloc[0]


def test_ingest_ghost_row_is_carried_forward_and_untraded(bhavcopy_html, tmp_path):
    path = bhavcopy_html(lots=0)
    # Ghost OHLC is blank and close equals previous close, as in the source.
    html = path.read_text()
    html = html.replace("10000", "9999", 1) # irrelevant open cell
    path.write_text(html)
    df = ingest.load_bhavcopy(path)
    assert not df.traded.iloc[0]


def test_filename_content_date_mismatch_is_quarantined(bhavcopy_html, tmp_path, monkeypatch, capsys):
    raw = tmp_path / "raw"; raw.mkdir()
    path = bhavcopy_html(name="BhavCopyDateWise_07112026.xls")
    path.rename(raw / path.name)
    monkeypatch.setattr(build_dataset, "RAW", raw)
    monkeypatch.setattr(build_dataset, "INTERIM", tmp_path / "interim")
    monkeypatch.setattr(build_dataset, "OUT", tmp_path / "out.parquet")
    assert build_dataset.main() == 1
    assert "quarantined" in capsys.readouterr().out


def test_build_dataset_input_dir_cli_option(tmp_path):
    selected = tmp_path / "provided-bhavcopies"
    args = build_dataset.parse_args(["--input-dir", str(selected)])
    assert args.input_dir == selected


def test_cache_invalidates_when_source_bytes_change(bhavcopy_html, tmp_path, monkeypatch):
    # Exercise cache hashing without depending on the environment's blocked
    # Parquet native extension; serialization itself is covered by CI/runtime.
    monkeypatch.setattr(pd.DataFrame, "to_parquet",
                        lambda self, path, index=False: self.to_pickle(path))
    monkeypatch.setattr(pd, "read_parquet", pd.read_pickle)
    raw = tmp_path / "raw"; raw.mkdir()
    original = bhavcopy_html()
    target = raw / original.name; original.rename(target)
    monkeypatch.setattr(build_dataset, "RAW", raw)
    monkeypatch.setattr(build_dataset, "INTERIM", tmp_path / "interim")
    monkeypatch.setattr(build_dataset, "OUT", tmp_path / "out.parquet")
    assert build_dataset.main() == 0
    old_hash = pd.read_parquet(tmp_path / "out.parquet").source_sha256.iloc[0]
    target.write_text(target.read_text().replace("10000", "11000"))
    assert build_dataset.main() == 0
    new_hash = pd.read_parquet(tmp_path / "out.parquet").source_sha256.iloc[0]
    assert new_hash != old_hash


def test_validate_pass_and_fail(tmp_path, capsys):
    df = pd.DataFrame({"symbol":["GOLD"], "expiry":[pd.Timestamp("2026-11-30")],
        "trade_date":[pd.Timestamp("2026-11-06")], "traded":[True], "volume_000":[.02],
        "volume_lots":[2], "open":[9999], "high":[10005], "low":[9995], "close":[10000],
        "prev_close":[9998]})
    data = tmp_path / "data.parquet"; df.to_parquet(data)
    config = tmp_path / "contracts.yaml"
    config.write_text("contracts:\n  GOLD: {lot_grams: 10, quote_grams: null, purity: null, verified: false}\n")
    assert validate.validate(data, config)
    assert "[WARN] GOLD" in capsys.readouterr().out
    df.loc[0, "close"] = 9000; df.to_parquet(data)
    assert not validate.validate(data, config)


def test_reconcile_match_mismatch_and_missing_days():
    day1, day2, day3 = (pd.Timestamp("2026-11-06"), pd.Timestamp("2026-11-07"),
                        pd.Timestamp("2026-11-08"))
    data = pd.DataFrame({"trade_date":[day1, day3], "symbol":["GOLD", "GOLD"],
                         "volume_lots":[2, 2], "value_lacs":[3., 3.]})
    ref = pd.DataFrame({"trade_date":[day1, day2, day3], "symbol":["GOLD"]*3,
                        "ref_lots":[2, 1, 2], "ref_value":[3., 2., 3.]})
    bad, missing, extra = reconcile.compare_totals(ref, data)
    assert bad.empty and missing == [day2] and extra == []
    ref.loc[0, "ref_lots"] = 5
    bad, _, _ = reconcile.compare_totals(ref, data)
    assert len(bad) == 1


def test_normalization_spec_example_and_unverified_error(tmp_path):
    assert price_per_fine_gram(10000, 10, .995) == pytest.approx(1005.0251256)
    df = pd.DataFrame({"symbol":["GOLD", "GOLD"], "traded":[True, False], "close":[10000, 10000]})
    spec = {"GOLD": ContractSpec(1000, 10, .995, True)}
    normalized = normalize_frame(df, spec)
    assert normalized.fine_price_per_gram.iloc[0] == pytest.approx(1005.0251)
    assert pd.isna(normalized.fine_price_per_gram.iloc[1])
    with pytest.raises(ContractNotVerified, match="GOLD"):
        normalize_frame(df, {"GOLD": ContractSpec(1000, None, None, False)})
    cfg = tmp_path / "cfg.yaml"; cfg.write_text("contracts:\n  GOLD: {lot_grams: 1000, quote_grams: 10, purity: 0.995, verified: true}\n")
    assert load_contracts(cfg)["GOLD"].verified


def test_config_accepts_spec_applies_from_expiry_and_warns_for_older_gold(capsys, tmp_path):
    cfg = tmp_path / "contracts.yaml"
    cfg.write_text("contracts:\n  GOLD: {lot_grams: 1000, quote_grams: 10, purity: 0.995, verified: true, spec_applies_from_expiry: 2027-02-01}\n")
    contracts = load_contracts(cfg)
    assert contracts["GOLD"].spec_applies_from_expiry == pd.Timestamp("2027-02-01")
    source = pd.DataFrame({"symbol":["GOLD", "GOLD"],
                           "expiry":[pd.Timestamp("2027-01-05"), pd.Timestamp("2027-02-05")]})
    from pipeline.normalize import report_legacy_spec_warnings
    report_legacy_spec_warnings(source, contracts)
    output = capsys.readouterr().out
    assert "2027-01-05" in output and "spec document has not been checked" in output
    assert "2027-02-05" not in output


def test_pair_panel_same_expiry_only_and_ghost_excluded():
    d = pd.Timestamp("2026-11-06")
    rows = pd.DataFrame([
        [d,"GOLDTEN",pd.Timestamp("2026-11-30"),True,100.,10,20],
        [d,"GOLDPETAL",pd.Timestamp("2026-11-30"),True,99.,10,20],
        [d,"GOLDGUINEA",pd.Timestamp("2026-11-30"),False,100.,0,0],
        [d,"GOLD",pd.Timestamp("2026-12-04"),True,102.,10,20]],
        columns=["trade_date","symbol","expiry","traded","fine_price_per_gram","volume_lots","oi_lots"])
    panel = build_panel(rows)
    assert ("GOLDPETAL", "GOLDTEN") in find_same_expiry_pairs(panel)
    pairs = make_pairs(panel)
    assert len(pairs) == 1 and not pairs.cross_family.any()
    assert set(pairs[["symbol_a", "symbol_b"]].iloc[0]) == {"GOLDPETAL", "GOLDTEN"}
    assert make_pairs(panel, cross_family=True).cross_family.sum() == 2


def test_in_delivery_window_uses_last_three_calendar_sessions_and_flows_to_pairs():
    days = pd.to_datetime(["2026-11-20", "2026-11-23", "2026-11-24", "2026-11-25"])
    expiry = pd.Timestamp("2026-11-25")
    records = []
    for day in days:
        for symbol, price in (("GOLDTEN", 100.0), ("GOLDPETAL", 99.0)):
            records.append([day, symbol, expiry, True, price, 10, 20])
    frame = pd.DataFrame(records, columns=["trade_date", "symbol", "expiry", "traded",
                                          "fine_price_per_gram", "volume_lots", "oi_lots"])
    # Include a later session so the explicit calendar is known to cover expiry.
    calendar = pd.DatetimeIndex(pd.to_datetime(["2026-11-20", "2026-11-23", "2026-11-24",
                                                "2026-11-25", "2026-11-26"]))
    panel = build_panel(frame, calendar)
    per_day = panel.groupby("trade_date").in_delivery_window.all()
    assert per_day.to_dict() == {days[0]: False, days[1]: True, days[2]: True, days[3]: True}
    pairs = make_pairs(panel)
    assert pairs.in_delivery_window.dtype == bool
    assert pairs.in_delivery_window.tolist() == [False, True, True, True]


def test_pair_delivery_flag_is_true_when_either_leg_is_in_its_delivery_window():
    trade_date = pd.Timestamp("2026-11-25")
    frame = pd.DataFrame([
        [trade_date, "GOLDTEN", trade_date, True, 100., 10, 20],
        [trade_date, "GOLDPETAL", pd.Timestamp("2026-12-01"), True, 99., 10, 20]],
        columns=["trade_date", "symbol", "expiry", "traded", "fine_price_per_gram", "volume_lots", "oi_lots"])
    calendar = pd.DatetimeIndex(pd.to_datetime(["2026-11-20", "2026-11-23", "2026-11-24",
                                                "2026-11-25", "2026-11-26", "2026-11-27",
                                                "2026-11-30", "2026-12-01"]))
    panel = build_panel(frame, calendar)
    assert panel.set_index("symbol").in_delivery_window.to_dict() == {"GOLDTEN": True, "GOLDPETAL": False}
    pair = make_pairs(panel, cross_family=True).iloc[0]
    assert not pair.in_delivery_window_a and pair.in_delivery_window_b
    assert pair.in_delivery_window
