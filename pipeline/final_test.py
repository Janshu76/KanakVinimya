"""Explicitly authorized, one-time sealed-period evaluation.

This module is invoked only by ``python -m pipeline.run_all --final-test``.
The ordinary pipeline never opens sealed bhavcopy contents.
"""
from __future__ import annotations

import hashlib
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import backtest, costs, diagnostics, normalize, pairs, paths, reconcile, signals
from .ingest import load_bhavcopy

MARKER = paths.PROCESSED_DIR / "final_test_done.txt"
REPORT = paths.PROCESSED_DIR / "final_test_report.txt"
PHRASE = "RUN FINAL TEST ONCE"
CUTOFF = pd.Timestamp("2026-11-30")


class FinalTestError(RuntimeError):
    """A guard failed or the sealed evaluation could not be completed safely."""


def require_final_test_authorization(marker_path: Path, phrase: str) -> None:
    if Path(marker_path).exists():
        raise FinalTestError(f"final-test marker already exists: {marker_path}; evaluation is one-time")
    if phrase != PHRASE:
        raise FinalTestError(f"type the exact phrase {PHRASE!r} to authorize the final test")


def assert_development_partition_matches(combined: pd.DataFrame, stored: pd.DataFrame,
                                         cutoff: pd.Timestamp = CUTOFF) -> None:
    """Require exact row-for-row equality of the combined run's dev partition."""
    required = {"view", "entry_date"}
    if not required.issubset(combined.columns) or not required.issubset(stored.columns):
        raise FinalTestError("cannot verify development partition: trades lack view or entry_date")
    def dev(frame):
        view = frame.loc[frame.view.astype(str).str.startswith("COMBINED")].copy()
        return view.loc[pd.to_datetime(view.entry_date).le(cutoff)].copy()
    actual, expected = dev(combined), dev(stored)
    columns = sorted(set(actual.columns) | set(expected.columns))
    if set(actual.columns) != set(expected.columns):
        raise FinalTestError("development partition mismatch: trade columns differ")
    actual = actual.sort_values(columns, kind="stable", na_position="first").reset_index(drop=True)
    expected = expected.sort_values(columns, kind="stable", na_position="first").reset_index(drop=True)
    if not actual.equals(expected):
        raise FinalTestError(
            f"development partition mismatch: combined run has {len(actual)} rows; "
            f"stored development has {len(expected)} rows")


def assert_no_sealed_dates(frame: pd.DataFrame, date_columns: tuple[str, ...],
                           cutoff: pd.Timestamp = CUTOFF) -> None:
    for column in date_columns:
        if column in frame and pd.to_datetime(frame[column], errors="coerce").gt(cutoff).any():
            raise FinalTestError(f"development output contains sealed dates in {column}")


def _sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _git_commit() -> str:
    try:
        result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=paths.ROOT,
                                check=True, capture_output=True, text=True)
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unavailable"


def _sealed_change_summary(frame: pd.DataFrame, calendar: pd.DatetimeIndex) -> tuple[int, list[str]]:
    lookup = diagnostics._series_lookup(frame)
    records = []
    for episode in signals.flagged_episodes(frame, calendar):
        row = episode.iloc[0]
        if pd.Timestamp(row.trade_date).normalize() <= CUTOFF:
            continue
        record = {"pair": str(row.pair), "start": pd.Timestamp(row.trade_date).normalize()}
        for convention in ("optimistic", "executable"):
            for horizon in (1, 3, 5):
                value, _, _, _ = diagnostics.event_change(
                    frame, row, calendar, lookup, horizon, convention)
                record[f"{convention}_{horizon}"] = value
        records.append(record)
    lines = ["FLAGGED EPISODES AND SIGNED CHANGES (episode starts in sealed period):",
             "pair | episodes | optimistic_h1 | optimistic_h3 | optimistic_h5 | executable_h1 | executable_h3 | executable_h5"]
    for pair in diagnostics.EXPECTED_PAIRS:
        group = [record for record in records if record["pair"] == pair]
        fields = []
        for convention in ("optimistic", "executable"):
            for horizon in (1, 3, 5):
                values = [r[f"{convention}_{horizon}"] for r in group
                          if np.isfinite(r[f"{convention}_{horizon}"])]
                fields.append("NA" if not values else f"{float(np.mean(values)):.6f}")
        lines.append(f"{pair} | {len(group)} | " + " | ".join(fields))
    return len(records), lines


def _extract_view(report: str, view_name: str, model_names) -> str:
    lines = report.splitlines()
    marker = f"VIEW: {view_name}"
    try:
        begin = next(i for i, line in enumerate(lines) if line.startswith(marker))
    except StopIteration as exc:
        raise FinalTestError(f"backtest did not produce its {view_name!r} view") from exc
    end = next((i for i in range(begin + 1, len(lines)) if lines[i].startswith("VIEW: ")), len(lines))
    selected = lines[begin:end]
    concise = [selected[0]]
    in_metrics = False
    for line in selected[1:]:
        if line.startswith("PAIR:") or line.startswith("h="):
            concise.append(line)
            in_metrics = False
            continue
        if line.startswith("model | slippage_bps | gross | fees | net"):
            concise.append(line)
            in_metrics = True
            continue
        if in_metrics:
            cells = [cell.strip() for cell in line.split("|")]
            if cells and cells[0] in model_names and len(cells) >= 5:
                concise.append(" | ".join(cells[:5]))
                continue
            in_metrics = False
        # Per-expiry, placebo and other diagnostics are outside the frozen report scope.
    return "\n".join(concise)


def _build_sealed_dataset(files: list[Path], output_path: Path) -> pd.DataFrame:
    frames = []
    for path in files:
        frame = load_bhavcopy(path)
        requested = pd.Timestamp(paths.bhavcopy_filename_date(path))
        dates = pd.DatetimeIndex(pd.to_datetime(frame.trade_date).dt.normalize().unique())
        if not dates.equals(pd.DatetimeIndex([requested])):
            raise FinalTestError(f"sealed input date mismatch in {path.name}; refusing to analyse it")
        gold = frame[(frame.instrument == "FUTCOM") & frame.symbol.str.startswith("GOLD")].copy()
        if not gold.empty:
            frames.append(gold)
    if not frames:
        raise FinalTestError("no valid sealed gold bhavcopy rows were available")
    result = pd.concat(frames, ignore_index=True).sort_values(
        ["trade_date", "symbol", "expiry"]).reset_index(drop=True)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.to_parquet(output_path, index=False)
    return result


def run_final_test(reference: Path | None = None, *, input_fn=input) -> int:
    """Run the sealed evaluation only after the explicit phrase is entered."""
    lock = paths.PROCESSED_DIR / ".final_test.lock"
    try:
        if MARKER.exists():
            raise FinalTestError(f"final-test marker already exists: {MARKER}; evaluation is one-time")
        phrase = input_fn(f"Type {PHRASE!r} to continue: ")
        require_final_test_authorization(MARKER, phrase)
        lock.parent.mkdir(parents=True, exist_ok=True)
        try:
            with lock.open("x", encoding="utf-8") as handle:
                handle.write("final test in progress\n")
        except FileExistsError as exc:
            raise FinalTestError("another final-test process is already running") from exc

        config_paths = (paths.ROOT / "config" / "stage3.yaml", costs.CONFIG,
                        paths.ROOT / "config" / "contracts.yaml")
        hashes = {path.relative_to(paths.ROOT).as_posix(): _sha256(path) for path in config_paths}
        commit = _git_commit()
        print("FINAL TEST CONFIG SHA256")
        for name, digest in hashes.items():
            print(f"{name}: {digest}")
        print(f"git_commit: {commit}")

        chosen_reference = paths.discover_reference(reference)
        calendar = pairs.load_trading_calendar(chosen_reference)
        all_files, _ = paths.print_bhavcopy_inventory()
        _, sealed_files = paths.split_development_and_sealed(all_files)
        if not sealed_files:
            raise FinalTestError("no sealed-period bhavcopies are available")
        metadata = [paths.sealed_file_metadata(path) for path in sealed_files]
        if any(not row["date_matches"] for row in metadata):
            raise FinalTestError("a sealed bhavcopy filename date does not match its inside date")
        final_dir = paths.FINAL_TEST_DIR
        final_dir.mkdir(parents=True, exist_ok=True)
        sealed_path = final_dir / "gold_sealed.parquet"
        sealed = _build_sealed_dataset(sealed_files, sealed_path)
        development = pd.read_parquet(paths.PROCESSED_DIR / "gold_all.parquet")
        assert_no_sealed_dates(development, ("trade_date",))
        combined = pd.concat([development, sealed], ignore_index=True).sort_values(
            ["trade_date", "symbol", "expiry"]).reset_index(drop=True)
        combined_path = final_dir / "gold_all_combined.parquet"
        combined.to_parquet(combined_path, index=False)

        reconcile_result = reconcile.reconcile(chosen_reference, sealed_path)
        ref = reconcile.load_reference(chosen_reference)
        ref_days = pd.DatetimeIndex(sorted(ref.trade_date.unique()))
        sealed_days = pd.DatetimeIndex(sorted(pd.to_datetime(sealed.trade_date).dt.normalize().unique()))
        covered = [d for d in sealed_days if ref_days.min() <= d <= ref_days.max()]
        partial = [d for d in sealed_days if d < ref_days.min() or d > ref_days.max()]

        contracts_path = paths.ROOT / "config" / "contracts.yaml"
        contract_specs = normalize.load_contracts(contracts_path)
        normalized = normalize.normalize_frame(combined, contract_specs)
        normalized_path = final_dir / "gold_normalized_all.parquet"
        normalized.to_parquet(normalized_path, index=False)
        observed_dates = pd.DatetimeIndex(
            pd.to_datetime(normalized.trade_date).dt.normalize().unique()
        ).sort_values()
        calendar = pd.DatetimeIndex(sorted(set(calendar) | set(observed_dates))).normalize().sort_values()
        pair_frame = pairs.make_pairs(pairs.build_panel(normalized, calendar))
        pair_path = final_dir / "pairs_all.parquet"
        pair_frame.to_parquet(pair_path, index=False)
        cfg = signals.load_stage3_config()
        signal_frame = signals.analyze(normalized, pair_frame, calendar, cfg,
                                       contract_config=contracts_path, final_test=True)
        signal_path = final_dir / "signals_all.parquet"
        signal_frame.to_parquet(signal_path, index=False)

        # One 4b run over development plus sealed dates; it writes only under data/final_test.
        trade_path = final_dir / "trades_all.parquet"
        combined_backtest_report = final_dir / "backtest_all_internal.txt"
        last_day = max(sealed_days)
        views = (("COMBINED (HEADLINE)", cfg.development_start, last_day),
                 ("DEVELOPMENT", cfg.development_start, CUTOFF),
                 ("SEPTEMBER", pd.Timestamp("2026-09-01"), pd.Timestamp("2026-09-30")),
                 ("OCTOBER-NOVEMBER", pd.Timestamp("2026-10-01"), CUTOFF),
                 ("SEALED", CUTOFF + pd.Timedelta(days=1), last_day))
        bt_code, bt_reason = backtest.run_backtest(
            signal_path=signal_path, normalized_path=normalized_path, pairs_path=pair_path,
            trades_path=trade_path, report_path=combined_backtest_report,
            end_date=last_day, views=views, emit=False, development_end=CUTOFF)
        if bt_code != 0:
            raise FinalTestError(f"combined backtest failed: {bt_reason}")
        combined_trades = pd.read_parquet(trade_path)
        stored_dev_trades = pd.read_parquet(paths.PROCESSED_DIR / "trades.parquet")
        assert_development_partition_matches(combined_trades, stored_dev_trades)

        # No sealed result is emitted until the exact development partition check passes.
        episode_count, episode_lines = _sealed_change_summary(signal_frame, calendar)
        internal_report = combined_backtest_report.read_text(encoding="utf-8")
        model_names = {model.name for model in costs.load_costs().brokerage_models}
        sealed_backtest = _extract_view(internal_report, "SEALED", model_names)
        rec_status = "PARTIAL" if partial or reconcile_result.exit_code != 0 else "PASS"
        rec_line = (f"RECONCILIATION: {len(covered)} sealed dates within reference coverage; "
                    f"{len(partial)} dates labelled PARTIAL (outside reference coverage); overall {rec_status}.")
        lines = ["STAGE 4d — FINAL TEST (one-time, baseline z-score only)",
                 "Loud notice: sealed-period results are now displayed. Do not change frozen parameters.",
                 f"Development partition verification: PASS ({len(stored_dev_trades.loc[stored_dev_trades.view.astype(str).str.startswith('COMBINED')])} stored combined rows matched exactly).",
                 f"Sealed sessions: {len(sealed_days)} ({sealed_days.min().date()} through {sealed_days.max().date()}).",
                 rec_line, f"Flagged sealed episodes: {episode_count}.", *episode_lines,
                 "", "BACKTEST SAMPLE: n is tiny.", sealed_backtest]
        final_text = "\n".join(lines).rstrip() + "\n"
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(final_text, encoding="utf-8")
        timestamp = datetime.now(timezone.utc).isoformat()
        marker_text = (f"timestamp_utc={timestamp}\n" +
                       "\n".join(f"{name}_sha256={digest}" for name, digest in hashes.items()) +
                       f"\ngit_commit={commit}\n")
        with MARKER.open("x", encoding="utf-8") as handle:
            handle.write(marker_text)
        notice = "FINAL TEST COMPLETE — SEALED RESULTS DISPLAYED; PARAMETERS MUST REMAIN FROZEN."
        print("!" * len(notice))
        print(notice)
        print("!" * len(notice))
        print(final_text)
        print(f"Report saved -> {REPORT}")
        print(f"Marker saved -> {MARKER}")
        return 0
    except (OSError, ValueError, KeyError, TypeError, FinalTestError, AssertionError) as exc:
        print(f"FINAL TEST REFUSED/FAILED: {exc}")
        return 1
    finally:
        try:
            lock.unlink(missing_ok=True)
        except OSError:
            pass


def main() -> int:
    return run_final_test()


if __name__ == "__main__":
    sys.exit(main())
