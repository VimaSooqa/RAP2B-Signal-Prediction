# RAP2B signal prediction in A549 cells

A complete-case, gene-grouped nested cross-validation analysis of public AP-MS measurements from Kelly et al. (2020), Supplementary Table 2. The primary model is Ridge; random forest and two baselines are compared. The notebook implements tasks a–e.

## Input and setup
Download Supplementary Table 2 (`NIHMS1616975-supplement-3.xlsx`) from the [article and supplementary materials](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/) or [publisher](https://aacrjournals.org/cancerdiscovery/article/doi/10.1158/2159-8290.CD-19-1274/333769/p/Combined-Proteomic-and-Genetic-Interaction-Mapping). Preserve the workbook unchanged as `data/raw/kelly_table_2.xlsx`. Its SHA-256 is recorded in `input_manifest.csv`. Use the A549 worksheet. Preserve the actual access date; it is not recoverable from the notebook alone.

Rename the submitted notebook to `rap2b_analysis.ipynb`. Place these support files at the project root. Retain the original `results/` and `data/processed/` produced in the student's environment, including fold assignments and configuration JSON. In that original notebook kernel run `%run capture_environment.py` once to capture the pinned environment; use the Python version recorded in `environment.json` for replication. In a separate environment install dependencies with `python -m pip install -r requirements.txt`.

## One-command clean reproduction
From the project root, run:

```bash
python reproduce.py
```

This copies the verified workbook and notebook into a new `reproduced/` directory, executes the notebook, runs `verify_outputs.py` and compares original fold assignments, metrics and evidence candidates. It does not overwrite existing outputs. A failed check is reported as a failure rather than a successful reproduction. Rename an existing `reproduced/` directory before repeating. The ordinary notebook command is `python -m nbconvert --to notebook --execute rap2b_analysis.ipynb --output rap2b_analysis_executed.ipynb --ExecutePreprocessor.timeout=-1`.

## Outputs
- `data/processed/`: audited long data, exclusion list, modelling and annotation tables.
- `results/audit/`: coverage and exclusion/loss summaries.
- `results/validation/`: inner/outer gene assignments, fold summaries, baselines.
- `results/models/`: OOF predictions, tuning tables, model/library configuration.
- `results/metrics/`: overall, fold, state metrics and state MAE matrix.
- `results/feature_analysis/`: feature sets, predictions, paired differences.
- `results/biology/`: residuals, FDR selection, family sharing, state comparison, evidence cards.
- `results/figures/`: observed-versus-predicted, residual and feature-count plots.

## Reproduction status
The diagnostic run on a different software environment completed the notebook cells, but did not reproduce the original folds/results and one candidate was not annotated. See `reproduction_log.md`. Do not submit a diagnostic run as a successful reproduction. Run the clean command using the original pinned environment and retain its log, update any stale narrative numbers, and verify literature/annotations before final submission. The analysis plan is a retrospective record, not proof of advance registration.
