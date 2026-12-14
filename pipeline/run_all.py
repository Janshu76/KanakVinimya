"""Run the complete Stage 0–4b research pipeline in its required order."""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

from . import (backtest, build_dataset, diagnostics, export_site, lifecycle, noise_stationarity,
               normalize, pairs, paths, quality, reconcile, run_record, signals, validate)

CONFIG = paths.ROOT / "config" / "contracts.yaml"
DATASET = paths.PROCESSED_DIR / "gold_all.parquet"
NORMALIZED = paths.PROCESSED_DIR / "gold_normalized.parquet"
PAIRS = paths.PROCESSED_DIR / "pairs.parquet"


@dataclass
class Step:
    name: str
    status: str
    reason: str


def _summary(steps: list[Step]) -> None:
    print("\nRUN SUMMARY")
    print(f"{'STEP':<16} {'STATUS':<16} REASON")
    for step in steps:
        print(f"{step.name:<16} {step.status:<16} {step.reason}")


def _failed_finalize(steps, reference, reason):
    """Make downstream Stage 5 work explicit and record a failed run when possible."""
    steps.extend([Step("quality", "NOT PERFORMED", reason),
                  Step("lifecycle", "NOT PERFORMED", reason),
                  Step("export_site", "NOT PERFORMED", reason)])
    record_step = Step("run_record", "PASS", "failed-run status recorded")
    steps.append(record_step)
    try:
        record = run_record.create_record(steps, reference_path=reference)
        run_record.write_record(record)
    except Exception as exc:
        record_step.status = "FAIL"
        record_step.reason = f"could not record failed run ({type(exc).__name__}: {exc})"


def _final_outputs(steps, reference, calendar):
    """Write Stage 5 reports, export and provenance record after development steps."""
    try:
        report = quality.run_quality(reference)
        quality_ok = all(item["passed"] for item in report["validation_checks"]) and report["reconcile"]["exit_code"] == 0
        steps.append(Step("quality", "PASS" if quality_ok else "FAIL",
                          "development data-quality reports written" if quality_ok else "one or more report checks failed"))
    except Exception as exc:
        steps.append(Step("quality", "FAIL", f"{type(exc).__name__}: {exc}"))
        quality_ok = False
    try:
        _, lifecycle_summary = lifecycle.run_lifecycle(calendar)
        steps.append(Step("lifecycle", "PASS", f"{lifecycle_summary['sessions']} development contract-session rows"))
        lifecycle_ok = True
    except Exception as exc:
        steps.append(Step("lifecycle", "FAIL", f"{type(exc).__name__}: {exc}"))
        lifecycle_ok = False

    if quality_ok and lifecycle_ok:
        export_step = Step("export_site", "PASS", "development JSON export written")
        record_step = Step("run_record", "PASS", "written at end of run_all")
        steps.extend([export_step, record_step])
        try:
            # The run record bytes are finalized before export to establish the
            # provenance hash, then written last; exports deliberately do not
            # feed their own hashes back into that record.
            import pandas as pd
            def row_count(path):
                return int(len(pd.read_parquet(path))) if Path(path).is_file() else 0
            record = run_record.create_record(steps, reference_path=reference,
                row_counts={"dataset": row_count(DATASET), "normalized": row_count(NORMALIZED),
                            "pairs": row_count(PAIRS),
                            "signals": row_count(paths.PROCESSED_DIR / "signals.parquet")})
            provenance = run_record.record_hash(record)
            export_site.build_export(export_site.PUBLIC_DIR, "public", provenance,
                [{"step": s.name, "status": s.status, "reason": s.reason} for s in steps])
            run_record.write_record(record)
            print(f"Saved run record -> {run_record.OUTPUT}")
        except Exception as exc:
            steps[-2].status = "FAIL"
            steps[-2].reason = f"{type(exc).__name__}: {exc}"
            # The run record still captures the failed export attempt.
            try:
                failed_record = run_record.create_record(steps, reference_path=reference)
                run_record.write_record(failed_record)
            except Exception as record_exc:
                steps[-1].status = "FAIL"
                steps[-1].reason = f"could not write record ({type(record_exc).__name__}: {record_exc})"
    else:
        steps.append(Step("export_site", "NOT PERFORMED", "quality or lifecycle report failed"))
        steps.append(Step("run_record", "NOT PERFORMED", "required report/export phase did not complete"))


def run_pipeline(reference: Path | None = None, input_dir: Path | None = None,
                 reconcile_fn=None, final_test: bool = False) -> int:
    steps: list[Step] = []
    files, inventory = paths.print_bhavcopy_inventory((input_dir,) if input_dir else paths.BHAVCOPY_DIRS)
    files, sealed_files = paths.split_development_and_sealed(files)
    sealed_reason = f"SEALED: {len(sealed_files)} files held back, not analysed (counts only)"
    steps.append(Step("sealed inventory", "PASS", sealed_reason))
    if not files:
        steps.append(Step("inventory", "FAIL", "no bhavcopies found"))
        for name in ("build_dataset", "validate", "reconcile", "normalize", "pairs", "signals", "diagnostics [research-only]", "backtest [research-only]", "noise_stationarity [research-only]"):
            steps.append(Step(name, "NOT PERFORMED", "required earlier step did not produce input"))
        _failed_finalize(steps, reference, "required earlier step did not produce input")
        _summary(steps)
        return 1
    steps.append(Step("inventory", "PASS", f"{len(files)} unique bhavcopies inventoried across {len(inventory)} folders"))

    build_rc = build_dataset.main(files=files)
    steps.append(Step("build_dataset", "PASS" if build_rc == 0 else "FAIL",
                      f"exit code {build_rc}; output {DATASET}"))
    if build_rc != 0:
        for name in ("validate", "reconcile", "normalize", "pairs", "signals", "diagnostics [research-only]", "backtest [research-only]", "noise_stationarity [research-only]"):
            steps.append(Step(name, "NOT PERFORMED", "build_dataset did not complete successfully"))
        _failed_finalize(steps, reference, "build_dataset did not complete successfully")
        _summary(steps)
        return 1

    validate_ok = validate.validate(DATASET, CONFIG)
    print("\nOVERALL:", "PASS" if validate_ok else "FAIL")
    steps.append(Step("validate", "PASS" if validate_ok else "FAIL", "all configured dataset checks passed" if validate_ok else "one or more dataset checks failed"))
    if not validate_ok:
        for name in ("reconcile", "normalize", "pairs", "signals", "diagnostics [research-only]", "backtest [research-only]", "noise_stationarity [research-only]"):
            steps.append(Step(name, "NOT PERFORMED", "validation did not pass"))
        _failed_finalize(steps, reference, "validation did not pass")
        _summary(steps)
        return 1

    reconcile_call = reconcile_fn or reconcile.reconcile
    rec = reconcile_call(reference=reference, data_path=DATASET)
    print("\n" + rec.output)
    rec_pass = rec.exit_code == 0
    reason = "all covered trading days and symbol totals match" if rec_pass else f"reconcile exited {rec.exit_code}"
    steps.append(Step("reconcile", "PASS" if rec_pass else "FAIL", reason))
    if not rec_pass:
        for name in ("normalize", "pairs", "signals", "diagnostics [research-only]", "backtest [research-only]", "noise_stationarity [research-only]"):
            steps.append(Step(name, "NOT PERFORMED", "reconciliation did not pass"))
        _failed_finalize(steps, reference, "reconciliation did not pass")
        _summary(steps)
        return 1

    norm_rc = normalize.normalize_file(DATASET, CONFIG, NORMALIZED)
    steps.append(Step("normalize", "PASS" if norm_rc == 0 else "FAIL", f"exit code {norm_rc}; output {NORMALIZED}"))
    if norm_rc != 0:
        steps.append(Step("pairs", "NOT PERFORMED", "normalization did not complete successfully"))
        steps.append(Step("signals", "NOT PERFORMED", "normalization did not complete successfully"))
        steps.append(Step("diagnostics [research-only]", "NOT PERFORMED", "normalization did not complete successfully"))
        steps.append(Step("backtest [research-only]", "NOT PERFORMED", "normalization did not complete successfully"))
        steps.append(Step("noise_stationarity [research-only]", "NOT PERFORMED", "normalization did not complete successfully"))
        _failed_finalize(steps, reference, "normalization did not complete successfully")
        _summary(steps)
        return 1

    pair_rc = pairs.run_pairs(NORMALIZED, PAIRS, rec.calendar)
    steps.append(Step("pairs", "PASS" if pair_rc == 0 else "FAIL", f"exit code {pair_rc}; output {PAIRS}"))
    if pair_rc != 0:
        steps.append(Step("signals", "NOT PERFORMED", "pair generation did not complete successfully"))
        steps.append(Step("diagnostics [research-only]", "NOT PERFORMED", "pair generation did not complete successfully"))
        steps.append(Step("backtest [research-only]", "NOT PERFORMED", "pair generation did not complete successfully"))
        steps.append(Step("noise_stationarity [research-only]", "NOT PERFORMED", "pair generation did not complete successfully"))
        _failed_finalize(steps, reference, "pair generation did not complete successfully")
        _summary(steps)
        return 1

    signal_rc, signal_reason = signals.run_stage3(calendar=rec.calendar, final_test=final_test)
    steps.append(Step("signals", "PASS" if signal_rc == 0 else "FAIL", signal_reason))
    if signal_rc != 0:
        steps.append(Step("diagnostics [research-only]", "NOT PERFORMED", "Stage 3 signals did not complete successfully"))
        steps.append(Step("backtest [research-only]", "NOT PERFORMED", "Stage 3 signals did not complete successfully"))
        steps.append(Step("noise_stationarity [research-only]", "NOT PERFORMED", "Stage 3 signals did not complete successfully"))
        _failed_finalize(steps, reference, "Stage 3 signals did not complete successfully")
        _summary(steps)
        return 1

    diagnostics_rc, diagnostics_reason = diagnostics.run_diagnostics()
    steps.append(Step("diagnostics [research-only]", "PASS" if diagnostics_rc == 0 else "FAIL", diagnostics_reason))
    if diagnostics_rc == 0:
        backtest_rc, backtest_reason = backtest.run_backtest()
        steps.append(Step("backtest [research-only]", "PASS" if backtest_rc == 0 else "FAIL", backtest_reason))
        if backtest_rc == 0:
            stage4c_rc, stage4c_reason = noise_stationarity.run_stage4c()
            steps.append(Step("noise_stationarity [research-only]", "PASS" if stage4c_rc == 0 else "FAIL", stage4c_reason))
        else:
            steps.append(Step("noise_stationarity [research-only]", "NOT PERFORMED", "backtest did not complete successfully"))
    else:
        steps.append(Step("backtest [research-only]", "NOT PERFORMED", "diagnostics did not complete successfully"))
        steps.append(Step("noise_stationarity [research-only]", "NOT PERFORMED", "diagnostics did not complete successfully"))
    _final_outputs(steps, reference, rec.calendar)
    _summary(steps)
    return 0 if all(step.status == "PASS" for step in steps) else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, help="override automatic report discovery")
    parser.add_argument("--input-dir", type=Path, help="use this bhavcopy folder recursively")
    parser.add_argument("--final-test", action="store_true",
                        help="one-time sealed-period evaluation; parameters must not be changed afterwards")
    args = parser.parse_args(argv)
    if args.final_test:
        from .final_test import run_final_test
        return run_final_test(reference=args.reference)
    return run_pipeline(args.reference, args.input_dir, final_test=args.final_test)


if __name__ == "__main__":
    sys.exit(main())
