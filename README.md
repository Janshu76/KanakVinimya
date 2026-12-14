# KanakVinimya

Research pipeline for MCX gold futures contract data. It keeps each contract
identified by its symbol and expiry. Contract quotation units and purity are
read from `config/contracts.yaml` and must be verified before normalization.

## Setup

From the repository root in PowerShell:

```powershell
$PYTHON = 'C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe'
& $PYTHON -m pip install -r requirements.txt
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
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.run_all
```

`run_all` runs the development pipeline in order: input inventory and sealed
count, dataset build, validation, reconciliation, normalization, pairs, Stage 3
signals, Stage 4a diagnostics, the Stage 4b backtest, Stage 4c research, data
quality report, lifecycle panel, public JSON export, then the run record. Files
dated after November 30, 2026 are counted and held back; they are not analysed
by the default run. Each step appears in the summary with a status and reason.
Stage 3 signal parameters are registered in `config/stage3.yaml`; the fixed
development period is September 1 through November 30, 2026. The one-time
`--final-test` option is separate and is never part of the default run.

Stage 5 outputs are:

- `data/processed/data_quality_report.txt` and `.json`: daily row coverage,
  ghost shares, the seven validation checks, reconciliation counts, input hashes,
  specification warnings, and limitations.
- `data/processed/lifecycle.parquet` and `lifecycle_summary.txt`/`.json`:
  development-only contract/session state and contract summaries.
- `data/processed/run_record.json`: run timestamp, Git state, Python/package
  versions, config and input hashes, step status, row counts, and key output hashes.
- `python -m pipeline.verify_run`: verifies the recorded inputs/configs and
  prints `MATCH` or a list of mismatches.
- `site_data/`: deterministic public JSON and `SCHEMA.md`. Public data omits
  quoted prices, absolute volume, open interest, and exchange value. The JSON
  includes a counts-only final-test summary.
- `python -m pipeline.export_site --mode local`: writes the more detailed
  lifecycle export to `site_data_local/`, which is ignored by Git.

The public export can also be regenerated with `python -m pipeline.export_site`
after a successful full run. Its `generated_from_run` value is the SHA-256 of
the corresponding `run_record.json`.

Individual stages remain available:

```powershell
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.build_dataset
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.validate data/processed/gold_all.parquet config/contracts.yaml
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.reconcile
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.signals
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.diagnostics
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.verify_run
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.export_site
```

The builder checks each filename date against the date inside its file and
quarantines mismatches. Its per-file cache is invalidated when source bytes
change. Review all reported coverage and reconciliation issues.

After confirming quote units and purity for every required symbol in the MCX
specification and recording those facts with `verified: true`, normalize:

```powershell
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.normalize data/processed/gold_all.parquet config/contracts.yaml data/processed/gold_normalized.parquet
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pipeline.pairs data/processed/gold_normalized.parquet data/processed/pairs.parquet
```

Normalization uses price per fine gram and excludes ghost rows from prices.
Pair analysis includes only legs traded on the same date and expiry. It reports
descriptive statistics and sample counts; it does not make mispricing or
profitability claims.

## Tests

Run the synthetic, offline test suite from the repository root:

```powershell
C:\Users\jansh\AppData\Local\Programs\Python\Python312\python.exe -m pytest
```
