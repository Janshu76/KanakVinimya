from pathlib import Path

import pandas as pd
import pytest

from pipeline import paths, reconcile, run_all


REQUIRED_COLUMNS = ["Instrument", "Date", "Commodity", "Traded Contract (Lots)", "Total Value (Lakhs)"]


def write_report(path: Path, rows=None, columns=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    columns = columns or REQUIRED_COLUMNS
    rows = rows if rows is not None else ([["FUTCOM", "06 Nov 2026", "GOLD", 2, 3.0]] if columns == REQUIRED_COLUMNS
                                          else [["06 Nov 2026", "GOLD"]])
    path.write_text(pd.DataFrame(rows, columns=columns).to_html(index=False), encoding="utf-8")
    return path


def test_reference_discovered_recursively_from_nondefault_folder(tmp_path, monkeypatch, capsys):
    default = tmp_path / "reference"
    extra = tmp_path / "extra" / "nested"
    report = write_report(extra / "MCX_DateWise_Detail_report.xls")
    monkeypatch.setattr(paths, "REFERENCE_SEARCH_DIRS", (default, tmp_path / "extra"))
    assert paths.discover_reference() == report
    assert str(report) in capsys.readouterr().out


def test_two_reference_matches_exit_two_with_both_paths(tmp_path, monkeypatch):
    first = write_report(tmp_path / "a" / "DateWise_Detail_report.xls")
    second = write_report(tmp_path / "b" / "OtherDateWise_Detail_report.xls")
    monkeypatch.setattr(paths, "REFERENCE_SEARCH_DIRS", (tmp_path,))
    with pytest.raises(paths.DiscoveryError) as error:
        paths.discover_reference()
    assert error.value.exit_code == 2
    assert str(first) in str(error.value) and str(second) in str(error.value)


def test_no_reference_reports_searched_folders(tmp_path, monkeypatch):
    monkeypatch.setattr(paths, "REFERENCE_SEARCH_DIRS", (tmp_path / "one", tmp_path / "two"))
    with pytest.raises(paths.DiscoveryError, match="No DateWise Detail report found; searched:") as error:
        paths.discover_reference()
    assert str(tmp_path / "one") in str(error.value)


def test_reconcile_returns_exit_two_for_missing_and_ambiguous_report(tmp_path, monkeypatch):
    empty = tmp_path / "empty"
    monkeypatch.setattr(paths, "REFERENCE_SEARCH_DIRS", (empty,))
    missing = reconcile.reconcile(data_path=tmp_path / "unused.parquet")
    assert missing.exit_code == 2
    assert "searched:" in missing.output
    write_report(empty / "DateWise_Detail_report.xls")
    write_report(empty / "SecondDateWise_Detail_report.xls")
    ambiguous = reconcile.reconcile(data_path=tmp_path / "unused.parquet")
    assert ambiguous.exit_code == 2
    assert "Multiple DateWise Detail reports found" in ambiguous.output


def test_reconcile_returns_exit_two_for_missing_and_ambiguous_report(tmp_path, monkeypatch):
    empty = tmp_path / "empty"
    monkeypatch.setattr(paths, "REFERENCE_SEARCH_DIRS", (empty,))
    missing = reconcile.reconcile(data_path=tmp_path / "unused.parquet")
    assert missing.exit_code == 2
    assert "searched:" in missing.output
    write_report(empty / "DateWise_Detail_report.xls")
    write_report(empty / "SecondDateWise_Detail_report.xls")
    ambiguous = reconcile.reconcile(data_path=tmp_path / "unused.parquet")
    assert ambiguous.exit_code == 2
    assert "Multiple DateWise Detail reports found" in ambiguous.output


def test_wrong_reference_columns_exit_two(tmp_path):
    bad = write_report(tmp_path / "bad.xls", columns=["Date", "Commodity"])
    with pytest.raises(paths.DiscoveryError, match="Invalid reference report"):
        paths.discover_reference(bad)
    assert reconcile.reconcile(reference=bad, data_path=tmp_path / "unused.parquet").exit_code == 2


def run_fixture_reconcile(monkeypatch, report, data):
    monkeypatch.setattr(reconcile.pd, "read_parquet", lambda _path: data.copy())
    return reconcile.reconcile(reference=report, data_path=Path("synthetic.parquet"))


def test_reconcile_mismatch_exit_one(tmp_path, monkeypatch):
    report = write_report(tmp_path / "DateWise_Detail_report.xls")
    day = pd.Timestamp("2026-11-06")
    data = pd.DataFrame([[day, "GOLD", 9, 3.0]], columns=["trade_date", "symbol", "volume_lots", "value_lacs"])
    result = run_fixture_reconcile(monkeypatch, report, data)
    assert result.exit_code == 1
    assert "MISMATCHES" in result.output and "OVERALL: FAIL" in result.output


def test_reconcile_full_match_exit_zero(tmp_path, monkeypatch):
    report = write_report(tmp_path / "DateWise_Detail_report.xls")
    day = pd.Timestamp("2026-11-06")
    data = pd.DataFrame([[day, "GOLD", 2, 3.0]], columns=["trade_date", "symbol", "volume_lots", "value_lacs"])
    result = run_fixture_reconcile(monkeypatch, report, data)
    assert result.exit_code == 0
    assert "Symbol-days reconciled: 1 of 1" in result.output
    assert "OVERALL: PASS" in result.output


def test_data_outside_reference_coverage_is_unreconcilable_and_not_pass(tmp_path, monkeypatch):
    report = write_report(tmp_path / "DateWise_Detail_report.xls")
    data = pd.DataFrame([[pd.Timestamp("2026-11-06"), "GOLD", 2, 3.0],
                         [pd.Timestamp("2026-11-09"), "GOLD", 2, 3.0]],
                        columns=["trade_date", "symbol", "volume_lots", "value_lacs"])
    result = run_fixture_reconcile(monkeypatch, report, data)
    assert result.exit_code == 1
    assert "UNRECONCILABLE" in result.output and "2026-11-09" in result.output
    assert "OVERALL: PASS" not in result.output


def test_run_all_marks_downstream_not_performed_when_reconcile_cannot_run(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(paths, "print_bhavcopy_inventory",
                        lambda folders: ([tmp_path / "BhavCopy_06112026.xls"], {tmp_path: 1}))
    monkeypatch.setattr(run_all.build_dataset, "main", lambda files: 0)
    monkeypatch.setattr(run_all.validate, "validate", lambda data, config: True)
    monkeypatch.setattr(run_all.run_record, "create_record", lambda *_args, **_kwargs: {})
    monkeypatch.setattr(run_all.run_record, "write_record", lambda *_args, **_kwargs: "synthetic")
    unavailable = reconcile.ReconcileResult(2, "RECONCILE: ERROR: no report")
    assert run_all.run_pipeline(reconcile_fn=lambda **kwargs: unavailable) == 1
    output = capsys.readouterr().out
    assert "reconcile        FAIL" in output
    assert "normalize        NOT PERFORMED" in output
    assert "pairs            NOT PERFORMED" in output
    assert "export_site      NOT PERFORMED" in output
