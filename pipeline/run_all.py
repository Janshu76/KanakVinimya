"""Run the complete Stage 0–4b research pipeline in its required order."""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

from . import backtest, build_dataset, diagnostics, noise_stationarity, normalize, pairs, paths, reconcile, signals, validate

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


def run_pipeline(reference: Path | None = None, input_dir: Path | None = None,
                 reconcile_fn=None, final_test: bool = False) -> int:
    steps: list[Step] = []
    files, inventory = paths.print_bhavcopy_inventory((input_dir,) if input_dir else paths.BHAVCOPY_DIRS)
    files, sealed_files = paths.split_development_and_sealed(files)
    metadata_ok = True
    sealed_dates = []
    for sealed_file in sealed_files:
        metadata = paths.sealed_file_metadata(sealed_file)
        sealed_dates.append(metadata["filename_date"])
        print(f"SEALED FILE: date={metadata['filename_date']} sha256={metadata['sha256']} "
              f"filename_date_matches_inside_date={metadata['date_matches']}")
        metadata_ok &= metadata["date_matches"]
    if sealed_dates:
        date_range = f"{min(sealed_dates)} to {max(sealed_dates)}"
    else:
        date_range = "none"
    sealed_reason = f"SEALED: {len(sealed_files)} files held back ({date_range}), not analysed"
    steps.append(Step("sealed inventory", "PASS" if metadata_ok else "FAIL", sealed_reason))
    if not metadata_ok:
        steps.append(Step("inventory", "PASS", "bhavcopies inventoried; sealed file date check failed"))
        for name in ("build_dataset", "validate", "reconcile", "normalize", "pairs", "signals", "diagnostics [research-only]", "backtest [research-only]", "noise_stationarity [research-only]"):
            steps.append(Step(name, "NOT PERFORMED", "sealed file filename/content date mismatch"))
        _summary(steps)
        return 1
    if not files:
        steps.append(Step("inventory", "FAIL", "no bhavcopies found"))
        for name in ("build_dataset", "validate", "reconcile", "normalize", "pairs", "signals", "diagnostics [research-only]", "backtest [research-only]", "noise_stationarity [research-only]"):
            steps.append(Step(name, "NOT PERFORMED", "required earlier step did not produce input"))
        _summary(steps)
        return 1
    steps.append(Step("inventory", "PASS", f"{len(files)} unique bhavcopies inventoried across {len(inventory)} folders"))

    build_rc = build_dataset.main(files=files)
    steps.append(Step("build_dataset", "PASS" if build_rc == 0 else "FAIL",
                      f"exit code {build_rc}; output {DATASET}"))
    if build_rc != 0:
        for name in ("validate", "reconcile", "normalize", "pairs", "signals", "diagnostics [research-only]", "backtest [research-only]", "noise_stationarity [research-only]"):
            steps.append(Step(name, "NOT PERFORMED", "build_dataset did not complete successfully"))
        _summary(steps)
        return 1

    validate_ok = validate.validate(DATASET, CONFIG)
    print("\nOVERALL:", "PASS" if validate_ok else "FAIL")
    steps.append(Step("validate", "PASS" if validate_ok else "FAIL", "all configured dataset checks passed" if validate_ok else "one or more dataset checks failed"))
    if not validate_ok:
        for name in ("reconcile", "normalize", "pairs", "signals", "diagnostics [research-only]", "backtest [research-only]", "noise_stationarity [research-only]"):
            steps.append(Step(name, "NOT PERFORMED", "validation did not pass"))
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
        _summary(steps)
        return 1

    pair_rc = pairs.run_pairs(NORMALIZED, PAIRS, rec.calendar)
    steps.append(Step("pairs", "PASS" if pair_rc == 0 else "FAIL", f"exit code {pair_rc}; output {PAIRS}"))
    if pair_rc != 0:
        steps.append(Step("signals", "NOT PERFORMED", "pair generation did not complete successfully"))
        steps.append(Step("diagnostics [research-only]", "NOT PERFORMED", "pair generation did not complete successfully"))
        steps.append(Step("backtest [research-only]", "NOT PERFORMED", "pair generation did not complete successfully"))
        steps.append(Step("noise_stationarity [research-only]", "NOT PERFORMED", "pair generation did not complete successfully"))
        _summary(steps)
        return 1

    signal_rc, signal_reason = signals.run_stage3(calendar=rec.calendar, final_test=final_test)
    steps.append(Step("signals", "PASS" if signal_rc == 0 else "FAIL", signal_reason))
    if signal_rc != 0:
        steps.append(Step("diagnostics [research-only]", "NOT PERFORMED", "Stage 3 signals did not complete successfully"))
        steps.append(Step("backtest [research-only]", "NOT PERFORMED", "Stage 3 signals did not complete successfully"))
        steps.append(Step("noise_stationarity [research-only]", "NOT PERFORMED", "Stage 3 signals did not complete successfully"))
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
