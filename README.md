# RAP2B Signal Prediction

**Machine learning for proteomic signal prediction and biological candidate prioritization.**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)

## Overview

This project combines supervised regression and biological evidence to predict RAP2B-associated protein signals in A549 cells and prioritize candidates for further experimental investigation.

Using affinity purification–mass spectrometry (AP-MS) data from [Kelly et al. (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/), it predicts the published prey-specific RAP2B log10 NSAF signal from RAP1A, RAP1B and RAP2A measurements and nucleotide state (GDP/GTP). The target is not RAP2B protein abundance.

## Key results

The primary complete-case dataset contains **134 gene–state observations from 103 unique genes** (98 GDP, 36 GTP). An extended analysis allowing one missing comparator expands coverage to **581 observations from 449 genes**.

| Model | Complete-case MAE | Complete-case Spearman | Extended MAE | Extended Spearman |
|---|---:|---:|---:|---:|
| Training mean | 0.4580 | −0.0898 | 0.3882 | −0.0700 |
| Comparator median | 0.2897 | 0.7526 | 0.2675 | 0.6553 |
| Ridge regression | **0.2896** | **0.7574** | **0.2507** | **0.7073** |
| Random Forest | 0.3217 | 0.6899 | 0.2597 | 0.6863 |

All metrics are computed from held-out, out-of-fold predictions. The complete-case and extended analyses use different eligible populations; their absolute MAE values should not be interpreted as a direct paired comparison of the two populations.

<p align="center">
  <img src="results/figures/a549_observed_vs_predicted.png" alt="Observed versus out-of-fold predicted RAP2B signals" width="720">
</p>

### Statistical robustness

| Validation | Complete cases | Extended dataset |
|---|---:|---:|
| MAE difference (Ridge − median) | −0.00010 | −0.01677 |
| Paired gene-bootstrap 95% interval | [−0.02476, 0.02464] | [−0.02847, −0.00606] |
| Shuffled grouped splits favoring Ridge | 7/10 | 10/10 |
| Manual family-grouped Ridge MAE | 0.2868 | 0.2498 |

Ridge offers little improvement on complete cases, but reduces extended-data MAE by approximately 6.3%. Its conditional bootstrap interval excludes zero, and it outperforms the median in all ten repeated partitions. These intervals use fixed out-of-fold predictions and do not capture full retraining uncertainty.

### Feature and residual diagnostics

Adding RAP1B to RAP2A did not improve complete-case Ridge MAE at the reported precision (0.3008 in both configurations). Adding RAP1A reduced it to 0.2896. RAP1B–RAP2A Pearson correlation is 0.5252, indicating moderate association rather than near-duplicate features.

<p align="center">
  <img src="results/figures/a549_feature_count_curve.png" alt="Comparator feature count versus out-of-fold MAE" width="460">
  <img src="results/figures/a549_signal_correlation_heatmap.png" alt="RAP signal correlation matrix" width="360">
</p>

Ridge residuals correlate with observed RAP2B signals (Pearson r = 0.6118; Spearman ρ = 0.5924), so large residuals are not calibrated specificity scores.

<p align="center">
  <img src="results/figures/a549_residual_vs_observed.png" alt="Observed RAP2B signals versus Ridge prediction residuals" width="620">
</p>

Pooled GTP means exceed GDP means for all four proteins, but contrasts within the 31 paired genes do not show a uniform increase.

## Biological candidate assessment

Biological interpretation combines descriptive FDR-based family sharing, GDP/GTP contrasts, A549 non-RAP background detections, BioPlex interaction frequencies, CCLE/DepMap expression adjustment, curated IntAct/BioGRID evidence, UniProt/PubMed annotations and same-study HEK293 comparisons.

At FDR <= 0.05, 4 of 5 GDP and 2 of 3 GTP RAP2B-selected observations are also selected for at least one comparator within the complete-FDR universe.

| Candidate | GTP − GDP (log10 NSAF) | Interpretation |
|---|---:|---|
| RAP1GDS1 | −0.4424 | Robust family-shared association; known small-GTPase regulatory biology is compatible with sharing, but equal binding across states is not established. |
| CTNNA1 | −0.4503 | Frequent BioPlex background detection (30.74%) and negative contrast weaken an active-effector specificity hypothesis. |
| ANXA1 | +0.9615 | Positive contrast and relatively low BioPlex detection frequency (2.25%) support further investigation; independent evidence remains insufficient. |

<p align="center">
  <img src="results/figures/a549_evidence_heatmap.png" alt="Integrated evidence profile for eight RAP2B candidates" width="780">
</p>

See the [full candidate assessment](results/biology/a549_final_biological_assessment.csv) and [evidence cards](results/biology/a549_evidence_cards.md) for all eight candidates and supporting evidence.

**No candidate is conclusively established as a unique RAP2B-specific direct binding partner.**

## Candidate screening workflow

The notebook implements an exploratory screening function for new gene–state observations with measured RAP2B and all three comparator signals:

1. Estimate expected RAP2B signal as the median of RAP1A, RAP1B and RAP2A.
2. Flag absolute observed-minus-expected residuals greater than 0.5 log10 NSAF units.
3. Deprioritize flagged observations with BioPlex non-RAP detection frequency greater than 10%.
4. Review FDR, nucleotide-state contrast, protein identity and independent evidence before advancing candidates.

Thresholds are exploratory: the complete-case median absolute residual's 75th and 90th percentiles are 0.389 and 0.657, and the 90th percentile of BioPlex frequencies among the eight candidates is 10.8%. Missing signals or background evidence are flagged rather than treated as zero.

After executing the notebook:

```python
import pandas as pd

new_data = pd.read_csv("new_gene_state_measurements.csv")
screened = screen_rap2b_candidates(
    new_data, residual_threshold=0.5, background_threshold=0.10
)
candidates = screened.loc[
    screened["screen_status"].eq("Manual review candidate")
]
```

The user-supplied CSV must contain `gene`, `state`, `x_RAP1A`, `x_RAP1B`, `x_RAP2A`, `y_RAP2B` and `BioPlex_frequency` (a fraction in [0, 1]). Background frequencies must be obtained for new genes; the existing table covers only the eight investigated candidates. The function is defined in the notebook, not a standalone package. See the [screening example](results/biology/a549_screening_demo.csv).

## Methodology

- Audit raw records, retain source-row provenance, apply Luciferase and bait-gene exclusions, and define separate modelling and FDR eligibility criteria.
- Evaluate Ridge, Random Forest and two baselines with nested GroupKFold (5 outer, 3 inner folds), grouping by gene to avoid train–test gene overlap. FDR is not a predictor; scaling, imputation and tuning use training data only.
- Assess comparator feature sets, extended coverage, 1,000 paired gene-bootstrap replicates, ten shuffled grouped partitions and a manual family-grouped control. The primary seed is 2027; repeated validation uses seeds 2027–2036.

See the [analysis plan](analysis_plan.md) for complete settings and hyperparameter grids. It is a retrospective methodology record, not a prospective preregistration.

## Installation and data access

Install [Git LFS](https://git-lfs.com/) and clone the repository. The unfiltered BioPlex TSV is approximately **1.19 GB** and tracked using LFS. Allow additional disk space for reproduction.

```bash
git lfs install
git clone https://github.com/VimaSooqa/RAP2B-Signal-Prediction.git
cd RAP2B-Signal-Prediction
git lfs pull
```

If LFS fails, clone without LFS downloads (PowerShell shown):

```powershell
$env:GIT_LFS_SKIP_SMUDGE = "1"
git clone https://github.com/VimaSooqa/RAP2B-Signal-Prediction.git
Remove-Item Env:GIT_LFS_SKIP_SMUDGE
cd RAP2B-Signal-Prediction
```

On Linux/macOS, use `GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/VimaSooqa/RAP2B-Signal-Prediction.git` and enter the cloned directory. Download the [unfiltered BioPlex TSV](https://bioplex.hms.harvard.edu/data/BioPlex_BaitPreyPairs_noFilters_293T_10K_Dec_2019.tsv) and replace the LFS pointer at `data/raw/BioPlex_BaitPreyPairs_noFilters_293T_10K_Dec_2019.tsv`. The file must match the manifest size and SHA-256; do not modify the manifest to bypass mismatches.

### Python environment

The reference environment uses Python 3.13.17. Install pinned dependencies and select the same environment as the notebook kernel.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**Linux/macOS**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

### Input datasets

Preserve the following six original files in `data/raw/` without editing their contents.

| Local filename | Dataset and source |
|---|---|
| `kelly_table_2.xlsx` | Kelly et al. (2020), Supplementary Table 2 — [publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/) |
| `Table_S2_Protein_Quant_Normalized.xlsx` | Nusinow et al. (2020), CCLE normalized protein expression — [data page](https://gygi.hms.harvard.edu/publications/ccle.html) |
| `BioPlex_BaitPreyPairs_noFilters_293T_10K_Dec_2019.tsv` | Unfiltered HEK293T bait–prey pairs — [download](https://bioplex.hms.harvard.edu/data/BioPlex_BaitPreyPairs_noFilters_293T_10K_Dec_2019.tsv) |
| `BioPlex_3.0_293T_DirectedEdges.tsv` | Filtered HEK293T directed interaction network — [download](https://bioplex.hms.harvard.edu/data/BioPlex_3.0_293T_DirectedEdges.tsv) |
| `intact_rap2b.tsv` | RAP2B interaction search export — [IntAct](https://www.ebi.ac.uk/intact/) |
| `biogrid_rap2b.tsv` | RAP2B interaction search export — [BioGRID](https://thebiogrid.org/) |

Reference datasets were obtained on 2026-12-05. Preserve the original snapshots, frozen API cache (`results/biology/api_cache/`) and API request log. The [input manifest](input_manifest.csv) records source URLs, dates, sizes and SHA-256 hashes. Live database exports may differ from the reference inputs.

## Reproducibility

**Latest local verification: PASS — 2026-12-07.** All 31 manifest entries passed integrity checks.

From the project root, using the configured Python environment:

```bash
python reproduce.py
```

On Windows, the equivalent is `.\.venv\Scripts\python.exe reproduce.py`; on Linux/macOS, `.venv/bin/python reproduce.py`.

The script verifies input sizes and hashes, stages inputs in a fresh directory, executes the notebook using frozen API responses, checks output file sets, compares CSVs numerically (`rtol=1e-9`, `atol=1e-15`) and compares JSON/Markdown content. Figures are checked for existence and nonzero size, not pixel equality. The API log's `cached` column is handled separately.

A new output directory can be specified with `python reproduce.py --out reproduced/check-01`. The directory must not already exist. Preserve the reference outputs in `results/` and `data/processed/`. The Random Forest reference uses `rf_n_jobs = 1`. Reproduction verifies agreement under the script's criteria in the tested environment; it does not rebuild the report or presentation.

See the [successful execution log](results/reproduction_log.txt).

## Repository structure

```text
.
├── rap2b_analysis.ipynb     # Main analysis and screening function
├── reproduce.py             # Clean reproduction
├── requirements.txt         # Pinned dependencies
├── input_manifest.csv       # Input provenance and hashes
├── analysis_plan.md          # Methodology
├── assistance_log.md         # Author and LLM contributions
├── data/                     # Raw and processed data
├── results/                  # Metrics, predictions, evidence and figures
├── report/                   # Research report
└── presentation/             # Presentation materials
```

### Selected outputs

| Output | Location |
|---|---|
| Model performance | [Primary](results/metrics/a549_model_comparison.csv), [Extended](results/metrics/a549_sensitivity_metrics.csv) |
| Out-of-fold predictions | [Primary](results/models/a549_oof_predictions.csv), [Extended](results/models/a549_sensitivity_oof.csv) |
| Bootstrap intervals | [Summary](results/metrics/a549_review_bootstrap_summary.csv) |
| Robustness checks | [Complete](results/metrics/a549_review_robustness_complete.csv), [Extended](results/metrics/a549_review_robustness_extended.csv) |
| Biological assessment | [Candidate table](results/biology/a549_final_biological_assessment.csv) |
| Evidence cards | [Eight candidates](results/biology/a549_evidence_cards.md) |
| Reproduction | [Execution log](results/reproduction_log.txt) |

## Limitations

- Non-random missingness and unequal nucleotide-state coverage limit the analysis. Gene grouping prevents direct gene overlap, but the limited manual family control does not eliminate all biological dependence.
- Performance estimates apply to held-out prey genes within the processed A549 study, not independent laboratories or cell lines.
- AP-MS co-purification, FDR selection and large residuals do not establish direct binding or specificity. CCLE normalized expression is not absolute abundance; BioPlex detection may reflect shared biology as well as technical background.
- The same-study HEK293 comparison is not independent external validation. Missing evidence is not evidence of absence. Manual identifier screening does not establish peptide-level ambiguity, and screening thresholds require experimental validation.

## References and transparency

- Kelly et al. (2020). *Combined Proteomic and Genetic Interaction Mapping Reveals New RAS Effector Pathways and Susceptibilities*. [PMID 32727735](https://pubmed.ncbi.nlm.nih.gov/32727735/).
- Morris et al. (2014). *Affinity purification–mass spectrometry and network analysis to understand protein–protein interactions*. [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC4332878/).
- Bernett et al. (2024). *Guiding questions to avoid data leakage in biological machine learning applications*. [Article](https://www.nature.com/articles/s41592-024-02362-y).
- Pedregosa et al. (2011). *Scikit-learn: Machine Learning in Python*. [JMLR](https://jmlr.org/papers/v12/pedregosa11a.html).
- Nusinow et al. (2020). *Quantitative Proteomics of the Cancer Cell Line Encyclopedia*. [CCLE](https://gygi.hms.harvard.edu/publications/ccle.html).
- Luck et al. (2020). *A reference map of the human binary protein interactome*. [PMID 32296183](https://pubmed.ncbi.nlm.nih.gov/32296183/).

Database provenance and functional literature are documented in the manifest and biological outputs. Author contributions and LLM assistance are disclosed in [assistance_log.md](assistance_log.md).

**Author:** Artem Zykov
