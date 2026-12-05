# Predicting RAP2B AP-MS signals in A549 cells

The analysis predicts the recorded RAP2B signal for held-out prey genes using RAP1A, RAP1B and RAP2A measurements and nucleotide state. The 134 complete gene–state rows represent 103 published prey labels. Ridge and the comparator median have nearly identical pooled out-of-fold MAE (0.2896 and 0.2897).

[Four-page report](report/RAP2B-report.pdf) · [Six-slide demonstration](presentation/RAP2B-demo.pdf) · [Ten-minute speaker guide](presentation/DEMO.md) · [Five evidence cards](results/biology/a549_evidence_cards.md)

## Reproduce

Use Python **3.13.17** and the pinned packages in `requirements.txt`. From a fresh virtual environment install them with `python -m pip install -r requirements.txt`. Install [Tectonic](https://tectonic-typesetting.github.io/) on PATH for the PDFs (verified with 0.17.0). Its first build needs internet access to populate the TeX package cache. The scientific inputs are bundled.

From the repository root run:

```sh
python reproduce.py
```

The command creates a new directory under `reproduced/` for every run. Use `--out PATH` to select a new, empty destination that does not yet exist. It verifies both input hashes, executes the notebook's Python cells in order, audits identifier mappings, checks the outputs and compares all reference CSVs, model settings and evidence cards. It then generates the final PDFs using that run's tables and figures. The log in the run directory records errors or success. No Jupyter server, kernel installation or nbconvert is needed. A ready-to-run numerical and source-row check on the supplied results is `python verify_outputs.py`.

## Data preparation and provenance

Use Kelly et al. (2020), Supplementary Table 2, the Excel attachment called `NIHMS1616975-supplement-3.xlsx` in the [PMC supplementary materials](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/#SD3). Keep the original workbook at `data/raw/kelly_table_2.xlsx`. Section a of `rap2b_analysis.ipynb` provides the field dictionary, parser, ten-record check and synthetic missing-comparator example. The A549 header occupies row 1, so a zero-based pandas row index maps to Excel row index + 2. Source keys in each modelling row name all four baits. The fixed background set contains A549 Luciferase prey with numeric FDR at most 0.10. Literal GDP/GTP qualifier values specify state.

The manifest records both preserved inputs, URLs, hashes and the meaning of each access date. For the identifier audit, the compressed UniProt TSV contains reviewed human records, release 2026_04. The audit first checks published labels against primary names, then checks synonyms. It reports every candidate accession for ambiguous labels. Missing or ambiguous accession mappings remain flagged. They do not change the original gene labels, model features or splits. In particular, three model labels have no reviewed accession match, and NACA has two. See `results/audit/a549_identifier_mapping.csv`.

## Files

- `analysis_plan.md` records the assignment design and the timing of the written plan.
- `data/processed/` contains the exclusion list, audited and retained observations, linked annotations and modelling table.
- `results/audit/` and `results/validation/` contain coverage, eligibility, gene assignments, fold counts and validation checks.
- `results/models/`, `results/metrics/` and `results/feature_analysis/` contain predictions, configurations, fold metrics, the 2 × 2 MAE matrix and paired feature comparisons.
- `results/biology/` and `results/figures/` contain residuals, family sharing, threshold counts, evidence cards and plots. The literature search scope is documented in `assistance_log.md`.
- `report/main.tex` and `presentation/main.tex` are the final PDF sources. `report/extended.tex` retains the earlier longer manuscript and uses the existing section files. `build_documents.py` derives the shared TeX tables from the evaluated CSVs.
- `reproduction_log.md` records the clean-run outcome. `assistance_log.md` records contributions and a source-row verification example.
