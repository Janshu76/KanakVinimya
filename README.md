# KanakVinimya

Research pipeline for MCX gold futures contract data. It keeps each contract
identified by its symbol and expiry. Contract quotation units and purity are
read from `config/contracts.yaml` and must be verified before normalization.

## Setup

From the repository root in PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The canonical folders are defined in `pipeline/paths.py`: `data/raw/` for
bhavcopies, `data/reference/` for the MCX date-wise report, `data/interim/` for
per-day cache files, and `data/processed/` for outputs. Discovery also includes
existing extra folders such as `data/refrence_datewise/` and `data/raw_json/`.
Bhavcopies are HTML tables despite the `.xls` suffix. The pipeline reads, but
never modifies, files in raw and reference folders.

The reference report is discovered recursively by its
`*DateWise*Detail_report*.xls` filename. Exactly one valid report must be found;
pass `--reference PATH` to override discovery.

## Run order

```powershell
.\.venv\Scripts\python.exe -m pipeline.run_all
```

`run_all` executes inventory, build, validation, reconciliation, normalization,
pair analysis, the descriptive Stage 3 baseline signal, and research-only Stage
4a diagnostics in order. It reports
skipped steps explicitly and returns a nonzero status unless every step passes.
Stage 3 signal parameters are registered in `config/stage3.yaml`; the development
period runs from September through November 2026 and dates after November 30 are
sealed. Stage 4a reads `signals.parquet` and writes `stage4a_report.txt` with
combined, September-only, and October–November-only research views. The one-time
`--final-test` option evaluates the sealed September period and writes a marker;
it is not part of the default run. Individual stages remain available:

```powershell
.\.venv\Scripts\python.exe -m pipeline.build_dataset
.\.venv\Scripts\python.exe -m pipeline.validate data/processed/gold_all.parquet config/contracts.yaml
.\.venv\Scripts\python.exe -m pipeline.reconcile
.\.venv\Scripts\python.exe -m pipeline.signals
.\.venv\Scripts\python.exe -m pipeline.diagnostics
```

The builder checks each filename date against the date inside its file and
quarantines mismatches. Its per-file cache is invalidated when source bytes
change. Review all reported coverage and reconciliation issues.

After confirming quote units and purity for every required symbol in the MCX
specification and recording those facts with `verified: true`, normalize:

```powershell
.\.venv\Scripts\python.exe -m pipeline.normalize data/processed/gold_all.parquet config/contracts.yaml data/processed/gold_normalized.parquet
.\.venv\Scripts\python.exe -m pipeline.pairs data/processed/gold_normalized.parquet data/processed/pairs.parquet
```

Normalization uses price per fine gram and excludes ghost rows from prices.
Pair analysis includes only legs traded on the same date and expiry. It reports
descriptive statistics and sample counts; it does not make mispricing or
profitability claims.

## Tests

Run the synthetic, offline test suite from the repository root:

```powershell
.\.venv\Scripts\python.exe -m pytest
```
