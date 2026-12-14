"""Reproducibility record for the development-only pipeline run."""
from __future__ import annotations

import hashlib
import importlib.metadata
import json
import platform
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from . import paths

OUTPUT = paths.PROCESSED_DIR / "run_record.json"
KEY_OUTPUTS = ("gold_all.parquet", "gold_normalized.parquet", "pairs.parquet", "signals.parquet",
               "stage3_report.txt", "stage4a_report.txt", "backtest_report.txt", "stage4c_report.txt",
               "data_quality_report.txt", "data_quality_report.json", "lifecycle.parquet",
               "lifecycle_summary.json", "trades.parquet")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def _git():
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=paths.ROOT, capture_output=True,
                                text=True, check=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain"], cwd=paths.ROOT,
                                    capture_output=True, text=True, check=True).stdout.strip())
        return commit, dirty
    except Exception:
        return None, None


def collect_inputs(reference_path: Path | None = None) -> dict:
    found = paths.discover_bhavcopies()[0]
    development, _sealed = paths.split_development_and_sealed(found)
    reference = paths.discover_reference(reference_path)
    def identity(p):
        try:
            return p.resolve().relative_to(paths.ROOT.resolve()).as_posix()
        except ValueError:
            return str(p.resolve())
    return {"bhavcopies": {identity(p): sha256(p) for p in development},
            "reference": {identity(reference): sha256(reference)},
            "configs": {identity(p): sha256(p)
                        for p in sorted((paths.ROOT / "config").glob("*.yaml"))}}


def package_versions() -> dict:
    result = {"python": platform.python_version(), "packages": {}}
    for dist in importlib.metadata.distributions():
        name = dist.metadata.get("Name")
        if name:
            result["packages"][name] = dist.version
    result["packages"] = dict(sorted(result["packages"].items(), key=lambda x: x[0].casefold()))
    return result


def create_record(steps, reference_path: Path | None = None, row_counts: dict | None = None) -> dict:
    commit, dirty = _git()
    outputs = {}
    for name in KEY_OUTPUTS:
        p = paths.PROCESSED_DIR / name
        if p.is_file():
            outputs[name] = {"sha256": sha256(p), "bytes": p.stat().st_size}
    return {"schema_version": 1, "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "git_commit": commit, "git_dirty": dirty, "python_and_packages": package_versions(),
            "input_hashes": collect_inputs(reference_path),
            "step_statuses": [{"step": s.name, "status": s.status, "reason": s.reason} for s in steps],
            "row_counts": row_counts or {}, "key_output_hashes": outputs}


def record_bytes(record: dict) -> bytes:
    return (json.dumps(record, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")


def record_hash(record: dict) -> str:
    return hashlib.sha256(record_bytes(record)).hexdigest()


def write_record(record: dict, path: Path = OUTPUT) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = record_bytes(record)
    path.write_bytes(payload)
    return hashlib.sha256(payload).hexdigest()


def verify_record(path: Path | None = None) -> list[str]:
    path = Path(path) if path is not None else OUTPUT
    record = json.loads(Path(path).read_text(encoding="utf-8"))
    ref_items = record.get("input_hashes", {}).get("reference", {})
    ref_path = Path(next(iter(ref_items))) if ref_items else None
    if ref_path is not None and not ref_path.is_absolute():
        ref_path = paths.ROOT / ref_path
    current = collect_inputs(ref_path)
    differences = []
    for category in ("bhavcopies", "reference", "configs"):
        expected = record.get("input_hashes", {}).get(category, {})
        actual = current.get(category, {})
        for key in sorted(set(expected) | set(actual)):
            if expected.get(key) != actual.get(key):
                differences.append(f"{category}: {key}")
    return differences


def main() -> int:
    changes = verify_record()
    if changes:
        print("MISMATCH")
        for item in changes:
            print(item)
        return 1
    print("MATCH")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
