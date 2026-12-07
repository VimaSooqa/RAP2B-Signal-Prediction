# Predicting RAP2B-associated protein signals in A549 cells

## Overview

This project investigates whether the published RAP2B AP-MS signal for a prey protein can be predicted from its RAP1A, RAP1B and RAP2A measurements in the same nucleotide state. The target is the published log10 NSAF value, not RAP2B protein abundance. GDP and GTP observations are pooled for modelling, with nucleotide state included as a feature.

The primary analysis uses Supplementary Table 2 from Kelly et al. (2020). It compares Ridge regression and Random Forest with two simple baselines using nested, gene-grouped cross-validation. Prediction residuals are subsequently interpreted using FDR-based family sharing, background interactions, protein expression and independent interaction evidence.

## Repository structure

```text
.
├── rap2b_analysis.ipynb       # Main analysis (sections a–e)
├── requirements.txt          # Pinned Python dependencies
├── reproduce.py              # Clean reproduction and output comparison
├── input_manifest.csv        # Input sources, access dates and SHA-256 hashes
├── analysis_plan.md          # Implemented analysis design and parameters
├── assistance_log.md         # LLM assistance and verification
├── README.md
├── data/
│   ├── raw/                  # Original input snapshots
│   └── processed/            # Generated modelling and annotation tables
├── results/
│   ├── audit/
│   ├── validation/
│   ├── models/
│   ├── metrics/
│   ├── feature_analysis/
│   ├── biology/
│   │   └── api_cache/         # Frozen UniProt/PubMed responses
│   ├── figures/
│   ├── analysis_configuration.json
│   └── reproduction_log.txt  # Retained successful run log
├── report/                   # Final written report
└── presentation/             # Demonstration materials
```

The notebook is the authoritative implementation. The analysis plan documents the implemented design retrospectively; it is not a prospective preregistration. The repository-level reproducibility materials address section f of the assignment.

## Input data and preparation

Place the six original files in `data/raw/` using the exact names below. Preserve the original workbook and TSV files without editing them. The notebook reads the A549 and HEK293 sheets directly from the Kelly workbook and generates its own processed exports, retaining original Excel source-row identifiers.

| Local filename | Dataset and source |
|---|---|
| `kelly_table_2.xlsx` | Kelly et al. (2020), Supplementary Table 2; [publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/) |
| `Table_S2_Protein_Quant_Normalized.xlsx` | Nusinow et al. (2020), CCLE normalized protein expression; [data page](https://gygi.hms.harvard.edu/publications/ccle.html) |
| `BioPlex_BaitPreyPairs_noFilters_293T_10K_Dec_2019.tsv` | Unfiltered HEK293T bait–prey pairs; [BioPlex download](https://bioplex.hms.harvard.edu/data/BioPlex_BaitPreyPairs_noFilters_293T_10K_Dec_2019.tsv) |
| `BioPlex_3.0_293T_DirectedEdges.tsv` | Filtered HEK293T directed interaction network; [BioPlex download](https://bioplex.hms.harvard.edu/data/BioPlex_3.0_293T_DirectedEdges.tsv) |
| `intact_rap2b.tsv` | RAP2B interaction search export; [IntAct](https://www.ebi.ac.uk/intact/) |
| `biogrid_rap2b.tsv` | RAP2B interaction search export; [BioGRID](https://thebiogrid.org/) |

The six local datasets were downloaded on 2026-12-05, as recorded during manifest preparation. Where the exact original download URL or database export version was not retained, the source landing page is provided instead. For IntAct and BioGRID, the preserved RAP2B search exports, rather than a new database query, define the reference inputs. New downloads from live databases may differ.

`input_manifest.csv` identifies the actual local snapshots by path, size, source URL, access date and SHA-256. It also includes the API response files used by the reference analysis. The saved API cache under `results/biology/api_cache/` is part of the reproducibility input and must not be deleted. The API request log records the corresponding queries and retrieval information.

## Installation

The reference notebook was developed with Python 3.13 (recorded notebook version: 3.13.17). Use the same Python environment for both notebook execution and command-line reproduction. Install the pinned packages from the project root.

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Linux/macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

In VS Code, select the new environment as the notebook kernel. For the commands below, `python` denotes the interpreter in which the dependencies have been installed; activate that environment or substitute its executable path. The notebook assumes that the working directory is the project root.

## Reproduce the submitted analysis

From the project root, run:

```bash
python reproduce.py
```

This is the documented reproduction command for the prepared submission. The submission must include the six raw inputs, the manifest, the frozen API cache and the reference outputs in `results/` and `data/processed/`. The script:

1. Verifies the sizes and SHA-256 hashes of all manifest entries and copies the inputs into a new directory under `reproduced/`.
2. Executes all notebook code cells in order in that directory. API calls must be satisfied by the preserved cache.
3. Checks that required outputs exist and that the generated and reference output file sets agree.
4. Compares CSV tables numerically (`rtol=1e-9`, `atol=1e-15`), compares JSON and Markdown content, and checks that regenerated figures exist and are nonempty. The API log's `cached` column is handled separately because the reference may have made live requests; the replay must use cached responses. Figures are not compared pixel by pixel.
5. Writes `reproduction_log.txt` and reports `PASS` if all checks succeed.

An optional new output directory can be specified with `python reproduce.py --out reproduced/check-01`. The directory must not already exist. Reproduction requires additional disk space for input copies and generated outputs. It does not rebuild the report or presentation, which are separate submission documents.

### Preparing reference outputs and a manifest (only if needed)

For an initial reference build, open `rap2b_analysis.ipynb`, choose the installed kernel and run **Restart Kernel → Run All**. A first uncached literature retrieval requires internet access. Save the notebook and preserve all generated outputs and cache files. The final reproducibility-tested configuration uses `rf_n_jobs = 1`.

If no manifest has yet been created, run:

```bash
python reproduce.py --init-manifest
```

Supply the actual source URLs or documented source pages and access dates. This command creates a new manifest and refuses to overwrite an existing one. Do not regenerate the submitted manifest merely to bypass an input-integrity failure; investigate any changed input and document intentional updates.

### Reproduction status

A clean reproduction was executed on 2026-12-05 and returned `PASS`. After an initial discrepancy in Random Forest metrics, the final configuration was changed to single-worker execution and the reference analysis was rerun. The subsequent clean reproduction passed the script's output checks. This verifies reproducibility in the tested environment, not bitwise equivalence across arbitrary platforms. See `assistance_log.md` and `results/reproduction_log.txt` for the verification record.

## Analysis workflow

| Section | Purpose |
|---|---|
| a | Audit raw records, apply the fixed Luciferase and bait-gene exclusions, construct modelling/selection universes, quantify missingness. |
| b | Define permitted predictors and two baselines; construct nested gene-grouped folds and check leakage. |
| c | Tune and evaluate Ridge and Random Forest using held-out prey genes; report pooled and state-specific MAE and Spearman correlation. |
| d | Compare predefined feature sets and investigate sensitivity to incomplete comparator coverage using training-only imputation. |
| e | Interpret Ridge residuals, FDR sensitivity and family sharing; integrate background, DepMap/CCLE, BioPlex, IntAct/BioGRID and HEK293 evidence. |

The primary predictors are the three comparator log10 NSAF measurements and a binary GDP/GTP state indicator. The target is RAP2B log10 NSAF. FDR is used for descriptive biological interpretation, not as a predictor. The random seed is 2027, with five outer and three inner GroupKFold splits. The complete settings and hyperparameter grids are specified in `analysis_plan.md` and the exported configuration files.

## Main findings

- The primary complete-case analysis includes 134 gene–state observations (103 unique genes): 98 GDP and 36 GTP. The sensitivity analysis expands coverage to 581 observations (449 unique genes).
- The complete-case Ridge MAE is approximately 0.2896, compared with 0.2897 for the comparator-median baseline and 0.4580 for the training-mean baseline. The learned model provides little additional predictive value on complete cases. On the extended dataset, Ridge MAE is approximately 0.2507 versus 0.2675 for the comparator median. These differences are descriptive, not established statistical improvements.
- At the primary FDR cutoff of 0.05, 4 of 5 selected RAP2B observations in GDP and 2 of 3 in GTP are shared with the comparator family.
- RAP1GDS1 is the strongest supported family-shared candidate. CTNNA1 has substantial evidence of frequent background detection, while ANXA1 remains a provisional, unconfirmed RAP2B-only candidate under the primary selection rule.
- No candidate is conclusively established as a unique RAP2B-specific direct binding partner.

The exact final values, including Random Forest metrics, are recorded in the regenerated result tables rather than duplicated here.

## Key outputs

| Output | Location |
|---|---|
| Audited records and source-row provenance | `data/processed/a549_audited_long.csv` |
| Fixed Luciferase exclusion list | `data/processed/luciferase_background_exclusions.csv` |
| Modelling table | `data/processed/a549_model_data.csv` |
| Coverage | `results/audit/a549_coverage.csv` |
| Gene splits | `results/validation/a549_outer_folds.csv`, `results/validation/a549_inner_folds.csv` |
| Validation checks | `results/validation/a549_validation_summary.csv` |
| Model settings | `results/models/a549_model_configuration.json` |
| Out-of-fold predictions | `results/models/a549_oof_predictions.csv` |
| Model comparison | `results/metrics/a549_model_comparison.csv` |
| State-specific MAE | `results/metrics/a549_state_mae_matrix.csv` |
| Sensitivity metrics | `results/metrics/a549_sensitivity_metrics.csv` |
| Family sharing | `results/biology/a549_family_sharing_summary.csv` |
| Threshold sensitivity | `results/biology/a549_threshold_sensitivity.csv` |
| Eight evidence cards | `results/biology/a549_evidence_cards.md` |
| Final biological assessment | `results/biology/a549_final_biological_assessment.csv` |
| Final interpretation | `results/biology/a549_final_conclusions.md` |
| Observed vs. predicted plot | `results/figures/a549_observed_vs_predicted.png` |
| Ridge residual plot | `results/figures/a549_ridge_residual_plot.png` |
| Comparator-feature-count curve | `results/figures/a549_feature_count_curve.png` |

## Interpretation and limitations

The complete-case analysis is affected by non-random missingness and unequal nucleotide-state coverage. Gene grouping prevents direct gene overlap between training and test partitions, but does not eliminate biological dependence between related proteins or members of the same complex. Performance estimates apply to held-out prey genes within the processed A549 study, not independent laboratories or cell contexts.

AP-MS co-purification, FDR selection and positive prediction residuals do not establish direct binding or biological specificity. Non-RAP detection may reflect shared biology as well as technical background. CCLE normalized protein expression is not an absolute abundance measurement. The HEK293 comparison uses the same study and lacks complete state and comparator information; it is not independent external validation. An unavailable measurement or publication is not proof of no interaction.

## References and assistance

- Kelly et al. (2020). *Combined Proteomic and Genetic Interaction Mapping Reveals New RAS Effector Pathways and Susceptibilities*. [PMID 32727735](https://pubmed.ncbi.nlm.nih.gov/32727735/).
- Nusinow et al. (2020). *Quantitative Proteomics of the Cancer Cell Line Encyclopedia*. [CCLE data page](https://gygi.hms.harvard.edu/publications/ccle.html).
- Luck et al. (2020). *A reference map of the human binary protein interactome*. [PMID 32296183](https://pubmed.ncbi.nlm.nih.gov/32296183/).
- BioPlex, IntAct, BioGRID, UniProt and PubMed: source snapshots and literature evidence are documented in the manifest and biological outputs.

LLM assistance and the student's contribution are described in `assistance_log.md`.
