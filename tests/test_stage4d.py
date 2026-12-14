from pathlib import Path

import pandas as pd
import pytest

from pipeline import final_test, paths, reconcile, run_all


def test_final_test_refuses_existing_marker(tmp_path):
    marker = tmp_path / "final_test_done.txt"
    marker.write_text("already done", encoding="utf-8")
    with pytest.raises(final_test.FinalTestError, match="already exists"):
        final_test.require_final_test_authorization(marker, final_test.PHRASE)


def test_final_test_requires_exact_phrase(tmp_path):
    marker = tmp_path / "final_test_done.txt"
    with pytest.raises(final_test.FinalTestError, match="exact phrase"):
        final_test.require_final_test_authorization(marker, "run final test once")
    final_test.require_final_test_authorization(marker, "RUN FINAL TEST ONCE")


def _trades(gross_values):
    return pd.DataFrame({
        "view": ["COMBINED (HEADLINE)"] * len(gross_values),
        "entry_date": pd.to_datetime(["2026-11-20", "2026-12-01"][:len(gross_values)]),
        "pair": ["GOLDPETAL/GOLDTEN"] * len(gross_values),
        "gross": gross_values,
    })


def test_final_test_aborts_on_development_partition_mismatch():
    combined = _trades([10.0, 20.0])
    stored = _trades([11.0])
    with pytest.raises(final_test.FinalTestError, match="development partition mismatch"):
        final_test.assert_development_partition_matches(combined, stored)


def test_final_test_accepts_exact_development_partition():
    combined = _trades([10.0, 20.0])
    stored = _trades([10.0])
    final_test.assert_development_partition_matches(combined, stored)


def test_sealed_files_never_enter_development_input_and_do_not_change_it(tmp_path):
    september = tmp_path / "BhavCopyDateWise_01092026.xls"
    november = tmp_path / "BhavCopyDateWise_30112026.xls"
    december = tmp_path / "BhavCopyDateWise_01122026.xls"
    for file in (september, november, december):
        file.touch()
    dev_only, held_only = paths.split_development_and_sealed([september, november])
    dev_with_sealed, held_with_sealed = paths.split_development_and_sealed(
        [september, november, december])
    assert dev_only == dev_with_sealed == [september, november]
    assert held_only == []
    assert held_with_sealed == [december]

    outputs = pd.DataFrame({"trade_date": pd.to_datetime(["2026-09-01", "2026-11-30"]),
                            "expiry": pd.to_datetime(["2026-12-31", "2026-12-31"])})
    final_test.assert_no_sealed_dates(outputs, ("trade_date",))
    outputs.loc[len(outputs)] = [pd.Timestamp("2026-12-01"), pd.Timestamp("2026-12-31")]
    with pytest.raises(final_test.FinalTestError, match="sealed dates"):
        final_test.assert_no_sealed_dates(outputs, ("trade_date",))


def test_default_run_all_excludes_sealed_inputs_and_results_are_invariant(tmp_path, monkeypatch, capsys):
    dev = tmp_path / "BhavCopyDateWise_30112026.xls"
    sealed = tmp_path / "BhavCopyDateWise_01122026.xls"
    dev.touch(); sealed.touch()
    built_inputs = []

    def execute(files):
        monkeypatch.setattr(paths, "print_bhavcopy_inventory",
                            lambda _folders: (list(files), {tmp_path: len(files)}))
        monkeypatch.setattr(paths, "sealed_file_metadata", lambda path: {
            "filename_date": paths.bhavcopy_filename_date(path), "date_matches": True,
            "sha256": "synthetic"})
        monkeypatch.setattr(run_all.build_dataset, "main",
                            lambda files: built_inputs.append(tuple(Path(f).name for f in files)) or 0)
        monkeypatch.setattr(run_all.validate, "validate", lambda *_args: True)
        monkeypatch.setattr(run_all.normalize, "normalize_file", lambda *_args: 0)
        monkeypatch.setattr(run_all.pairs, "run_pairs", lambda *_args: 0)
        monkeypatch.setattr(run_all.signals, "run_stage3", lambda **_kwargs: (0, "synthetic signals"))
        monkeypatch.setattr(run_all.diagnostics, "run_diagnostics", lambda: (0, "synthetic diagnostics"))
        monkeypatch.setattr(run_all.backtest, "run_backtest", lambda: (0, "synthetic backtest"))
        monkeypatch.setattr(run_all.noise_stationarity, "run_stage4c", lambda: (0, "synthetic stage4c"))
        monkeypatch.setattr(run_all.quality, "run_quality", lambda *_args: {
            "validation_checks": [{"passed": True}], "reconcile": {"exit_code": 0}})
        monkeypatch.setattr(run_all.lifecycle, "run_lifecycle", lambda *_args: (None, {"sessions": 1}))
        monkeypatch.setattr(run_all.run_record, "create_record", lambda *_args, **_kwargs: {})
        monkeypatch.setattr(run_all.run_record, "record_hash", lambda *_args: "synthetic")
        monkeypatch.setattr(run_all.run_record, "write_record", lambda *_args, **_kwargs: "synthetic")
        monkeypatch.setattr(run_all.export_site, "build_export", lambda *_args, **_kwargs: None)
        result = run_all.run_pipeline(reconcile_fn=lambda **_kwargs: reconcile.ReconcileResult(
            0, "OVERALL: PASS", pd.date_range("2026-11-30", periods=1)))
        capsys.readouterr()
        return result

    assert execute([dev]) == 0
    assert execute([dev, sealed]) == 0
    assert built_inputs[0] == built_inputs[1] == (dev.name,)
