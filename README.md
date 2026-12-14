# RAP2B Signal Prediction

**Machine learning for proteomic signal prediction and biological candidate prioritization.**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9.1-F7931E?logo=scikitlearn&logoColor=white)
![Validation](https://img.shields.io/badge/validation-nested%20grouped%20CV-426B99)

## Overview

This project combines supervised regression and biological evidence to predict RAP2B-associated protein signals in A549 cells and prioritize candidates for further experimental investigation.

Using affinity purification–mass spectrometry (AP-MS) data from [Kelly et al. (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/), it predicts the published prey-specific RAP2B log10 NSAF signal from RAP1A, RAP1B and RAP2A measurements and nucleotide state (GDP/GTP). The target is not RAP2B protein abundance.

## Key results

The primary complete-case dataset contains **134 gene–state observations from 103 unique genes** (98 GDP, 36 GTP). An extended analysis allowing one missing comparator expands coverage to **581 observations from 449 genes**.

| Model | Complete-case MAE | Complete-case Spearman | Extended MAE | Extended Spearman |
|---|---:|---:|---:|---:|
| Training mean | 0.4580 | −0.0898 | 0.3882 | −0.0700 |
| Comparator median | 0.2897 | 0.7526 | 0.2675 | 0.6553 |
| Ridge regression | **0.2896** | **0.7574** | 0.2507 | **0.7073** |
| Random Forest | 0.3217 | 0.6899 | 0.2597 | 0.6863 |
| Median regression (post-hoc) | 0.2985 | 0.7387 | **0.2502** | 0.7062 |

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

Pooled GTP means exceed GDP means for all four proteins within the complete-case data. The RAP2B paired mean contrast is −0.1822 among 31 complete-case genes, but +0.2127 among all 437 audited genes with both target signals. These populations differ; the complete-case result must not be generalized to all genes.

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

The term RAP2B-only denotes selection relative to the three comparators in the assessable four-bait panel, not exclusivity across all baits. CTNNA1 is also selected for HRAS, NRAS and RADIL; ANXA1 for KRAS and RALA at q ≤ 0.05 across available conditions.

See the [full candidate assessment](results/biology/a549_final_biological_assessment.csv) and [evidence cards](results/biology/a549_evidence_cards.md) for all eight candidates and supporting evidence.

**No candidate is conclusively established as a unique RAP2B-specific direct binding partner.**

## Second post-hoc validation stage (f)

The original design and reference predictions are retained. The second stage adds retrospective sensitivity analyses rather than redefining the primary models or thresholds.

| Diagnostic | Main result | Output |
|---|---|---|
| Known-partner coverage | 51 mapped human physical partners; 11 GDP / 7 GTP measured after audit, 2 / 2 selected, 1 / 1 complete-model eligible | [Recall](results/biology/a549_known_partner_recall.csv) |
| f.2 · Перемешивание готовых отборов | Fixed RAP2B labels, shuffled comparator calls. One observed panel-only selection per state versus means of 4.204 GDP and 2.204 GTP. | [Summary](results/biology/a549_only_selection_permutation.csv) · [Draws](results/biology/a549_only_selection_permutation_draws.csv) |
| f.2 · Numerical signal permutation | Recomputed q values for all four baits in each draw. Mean panel-only counts were 1.092 GDP and 0.393 GTP. | [Reconstruction](results/biology/a549_kelly_fdr_reconstruction.csv) · [Summary](results/biology/a549_signal_selection_permutation.csv) · [Draws](results/biology/a549_signal_selection_permutation_draws.csv) |
| Family sharing | GDP 4/5, exact 95% CI 0.284–0.995; GTP 2/3, CI 0.094–0.992 | [Intervals](results/biology/a549_family_sharing_summary.csv) |
| Background thresholds | Integrated candidate classifications unchanged under the specified panel-only rule at 5%, 10% and 20% | [Sensitivity](results/biology/a549_verdict_threshold_sensitivity.csv) |
| Conditional median regression | MAE 0.2985 complete and 0.2502 extended; no established advantage over Ridge | [Quantile regression](results/metrics/a549_quantile_regression.csv) |
| f.6 · Held-out R² | Pooled Ridge R² was 0.6163 complete and 0.5859 extended. Median regression R² in GDP / GTP was 0.5673 / 0.6039 complete and 0.5834 / 0.5728 extended. | [Comparison](results/metrics/a549_model_comparison.csv) · [By state](results/metrics/a549_oof_r2_by_state.csv) · [Predictions](results/models/a549_quantile_regression_predictions.csv) |
| Individual comparators | RAP2A is strongest; Ridge MAE 0.3008 with state and 0.2955 without state | [Single comparator](results/feature_analysis/a549_single_comparator_metrics.csv) |
| Planning simulation | First tested size reaching 80% conditional power: 384 genes (~497 rows) for ΔMAE = −0.017; 449 genes/581 rows available | [Power](results/metrics/a549_sample_size_power.csv) |
| f.9 · Extreme errors | Ridge had lower MAE at 3 of 11 cumulative removal steps on complete cases and all 11 on extended data. | [Individual deletions](results/metrics/a549_outlier_sensitivity.csv) · [Cumulative results](results/metrics/a549_cumulative_outlier_sensitivity.csv) · [Plot](results/figures/a549_cumulative_outlier_sensitivity.png) |
| Coverage | RAP1B missing for 683/728 valid GTP target observations, sole missing comparator in 314 | [Coverage](results/audit/a549_bait_state_coverage.csv) |
| Scale and exclusions | Training-centered median MAE 0.2905 / 0.2643; strong excluded signals retained in a diagnostic table | [Scale](results/audit/a549_bait_scale_summary.csv), [Top excluded](results/audit/a549_top_excluded.csv) |
| Paired state contrasts | All 437 paired target genes: mean +0.2127, 70.94% positive; complete paired subset: mean −0.1822, 32.26% positive | [Distribution](results/biology/a549_state_delta_distribution.csv) |
| f.14 · Continuous background | Three of 16 state categories changed under the 90th percentile rule. Every state passing primary FDR kept its category. | [State decisions](results/biology/a549_continuous_background_verdict_sensitivity.csv) · [Correlations](results/biology/a549_background_values_correlations.csv) |
| HEK293 model | Separately trained single-comparator Ridge, 80 genes: MAE 0.2380, R² 0.0971 | [Model](results/metrics/hek293_two_bait_model.csv) |
| Cross-context overlap | Jaccard 0.0228 for full unique-record lists; 0.1500 among jointly assessable genes | [Overlap](results/biology/a549_hek293_selection_overlap.csv) |
| Empirical background-tail check | 767 GDP and 728 GTP observations; no BH-adjusted q ≤ 0.05; minimum q 0.1987 / 0.0546 | [Empirical summary](results/biology/a549_empirical_background_summary.csv) |
| Functional enrichment | g:Profiler: 0 GDP, 1 GTP and 6 any-state significant terms, all GO:CC | [Enrichment](results/biology/a549_pathway_enrichment.csv) |

<p align="center">
  <img src="results/figures/a549_state_delta_distribution.png" alt="Distribution of paired RAP2B nucleotide-state contrasts" width="650">
</p>

**Panel-only selection.** The panel covers 98 GDP and 36 GTP genes with four valid FDR values. The first test holds the selection counts fixed. The second shuffles the observed signals within each bait and state, preserves missing cells and recomputes FDR for every draw. On the original data all 5,187 decisions matched at q ≤ 0.05. Neither test models experimental noise.

| State | Observed RAP2B-only | Simulated count, central 95% | P(count ≥ 1), plus-one | CTNNA1 only | ANXA1 only |
|---|---|---|---|---|---|
| GDP | CTNNA1 | 0–3 | 0.689 | 43/1,000 | 10/1,000 |
| GTP | ANXA1 | 0–2 | 0.335 | Outside panel | 21/1,000 |

Candidate counts refer to the numerical test. These post-hoc frequencies do not estimate the probability that a particular biological interaction is false.

**Prediction stability.** Both checks use fixed out-of-fold predictions. Median regression estimates the conditional median. The deletion check compares Ridge with the row-wise median of available comparator signals. Rank rows once in each dataset by the larger absolute error and drop the first 0–10 rows from both methods. In complete cases Ridge wins at 0, 5 and 6 deletions only. In extended data MAE(Ridge) − MAE(median) stays between −0.01677 and −0.01514.

**State categories.** A signal above its background 90th percentile keeps its starting category. A signal at or below it receives the background-limited label. ANXA1 GDP (−0.3111), CALML3 GDP (−0.3421) and CALML5 GTP (−0.6186) all started below the required level of evidence for selection. CALML3 GTP lacks a measurement. Positive contrasts alone cannot establish an interaction. The gene-level assessment remains available separately.

### SAINTexpress-int sensitivity analysis (f.17)

We ran the [Windows SAINTexpress-int 3.6 executable](https://sourceforge.net/projects/saint-apms/files/) separately for GDP and GTP. The published per-gene log10 NSAF signals and 116 background values were converted to linear NSAF. **This is a nonstandard use of the intensity model.** NSAF is derived from spectral counts. The source provides neither measured MS1 intensities nor verified matched control and replicate identities for this analysis. The background positions represent each gene’s reference distribution. We did not use instrument blanks as controls, duplicate the single Luciferase experiment or infer raw counts.

| State | Full fit, BFDR ≤ 0.05 | Retained rows | Kelly q ≤ 0.05 | SAINT BFDR ≤ 0.05 on retained rows | Both | Refit on retained rows only |
|---|---:|---:|---:|---:|---:|---:|
| GDP | 4/799 | 767 | 43 | 3 | 3 | 2 |
| GTP | 755/755 | 728 | 217 | 728 | 217 | 728 |

In GDP, RAP1GDS1, TNNI1 and RHOA passed after audit. Refitting on retained rows moved RHOA above the cutoff (0.049 to 0.094). CTNNA1 GDP had BFDR 0.464. In GTP **every row passed**, including ANXA1. This cutoff cannot prioritize GTP candidates. Reordering background values independently within genes left the printed scores and BFDR unchanged. This check does not validate the controls. BFDR is reported to three decimal places by the program.

The original Kelly FDR remains primary. A spectral-count SAINTexpress-spc analysis remains unresolved because [PRIDE PXD015485](https://www.ebi.ac.uk/pride/archive/projects/PXD015485) does not establish a verified mapping of purifications, gel fractions and matched negative controls for this comparison. The empirical tail check above uses separate BH-adjusted probabilities and produced no selections in either state.

[State summary](results/biology/a549_saint_int_summary.csv) · [Audited comparisons](results/biology/a549_saint_int_comparison.csv) · [Eight candidates](results/biology/a549_saint_int_candidates.csv) · [Native outputs and input hashes](data/saint_int_3_6.zip)

**Enrichment.** [g:Profiler](https://biit.cs.ut.ee/gprofiler/) was queried using distinct genes selected at q ≤ 0.10 against measured genes with valid signal and FDR in each corresponding population. The custom-background g:SCS analysis found membrane-associated cellular components, particularly organelle and endoplasmic reticulum membranes, but no significant GO biological processes, molecular functions or Reactome pathways. Overlapping terms do not establish pathway activation. Exact requests and complete responses are frozen in the API cache and manifest.

See the [consolidated conclusions](results/biology/a549_final_conclusions.md), regenerated by f.19.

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

The original reference datasets were obtained on 2026-12-05. Later g:Profiler API retrieval dates are recorded in the manifest. Preserve the original snapshots, frozen API cache (`results/biology/api_cache/`) and API request log. The [input manifest](input_manifest.csv) records source URLs, dates, sizes and SHA-256 hashes. Live database exports may differ from the reference inputs.

## Reproducibility

**The supplied Codex clean-reproduction log records PASS on 14 December 2026 (native executable and reference comparison).** The [execution log](results/reproduction_log.txt) covers the revised notebook through f.19. The run verified 35 manifest entries, matched 152 CSV tables, 3 JSON files and 2 Markdown files, and regenerated 10 nonempty figures. The comparison does not test pixel equality.

From the project root, using the configured Python environment:

```bash
python reproduce.py
```

On Windows, the equivalent is `.\.venv\Scripts\python.exe reproduce.py`; on Linux/macOS, `.venv/bin/python reproduce.py`.

The manifest covers six original data files, 28 cached API responses including three g:Profiler snapshots, and one archive of native SAINTexpress-int outputs. The script checks file sizes and SHA-256 hashes, stages inputs in a fresh directory, blocks uncached GET and POST requests and runs the notebook. It checks the output file set and required files, compares CSVs numerically (`rtol=1e-9`, `atol=1e-15`) and compares JSON and Markdown content. It verifies API cache usage separately.

**Replay modes for f.17.** By default the notebook rebuilds and checks the 18 SAINT input files against their SHA-256 hashes and reads six saved native result tables. To rerun all six fits, extract [SAINTexpress_v3.6_Win64_binaries.zip](https://sourceforge.net/projects/saint-apms/files/SAINTexpress_v3.6_Win64_binaries.zip/download) on Windows. Set the following variable in the shell that launches the notebook or reproduction script. Adjust the executable path to match the installation.

```powershell
$env:SAINTEXPRESS_INT = (Resolve-Path .\saint\SAINTexpress-int.exe).Path
python reproduce.py
```

The notebook checks executable SHA-256 `14f95d552651a7348ca7eddafd9490b6b4eeabb64156b3aa99d702cee32ebaf9`, runs `SAINTexpress-int.exe -L116 -R1 inter.txt prey.txt bait.txt` in separate temporary directories and compares each complete parsed list.txt table with its archived counterpart. The Codex update package includes a copy at `saint/SAINTexpress-int.exe` and the downloaded distribution in `saint/`. The executable is optional for archived-result replay.

A new output directory can be specified with `python reproduce.py --out reproduced/check-01`. The directory must not already exist. Preserve the reference outputs in `results/` and `data/processed/`. The Random Forest reference uses `rf_n_jobs = 1`. Reproduction verifies agreement under the script's criteria in the tested environment; it does not rebuild the report or presentation.

For a future revision, retain the previous log until a new clean run passes.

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
└── report/                   # Research report
```

### Research documents

- [Research report](report/rap2b_report.pdf), updated to cover both post-hoc stages.
- The earlier presentation predates the additional analyses. The updated research report includes the state-specific results and sensitivity analyses in Appendix B.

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

- g:Profiler: Kolberg et al. (2023), [g:Profiler—interoperable web service for functional enrichment analysis and gene identifier mapping](https://doi.org/10.1093/nar/gkad347).

- Kelly et al. (2020). *Combined Proteomic and Genetic Interaction Mapping Reveals New RAS Effector Pathways and Susceptibilities*. [PMID 32727735](https://pubmed.ncbi.nlm.nih.gov/32727735/).
- Morris et al. (2014). *Affinity purification–mass spectrometry and network analysis to understand protein–protein interactions*. [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC4332878/).
- Bernett et al. (2024). *Guiding questions to avoid data leakage in biological machine learning applications*. [Article](https://www.nature.com/articles/s41592-024-02362-y).
- Pedregosa et al. (2011). *Scikit-learn: Machine Learning in Python*. [JMLR](https://jmlr.org/papers/v12/pedregosa11a.html).
- Nusinow et al. (2020). *Quantitative Proteomics of the Cancer Cell Line Encyclopedia*. [CCLE](https://gygi.hms.harvard.edu/publications/ccle.html).
- Luck et al. (2020). *A reference map of the human binary protein interactome*. [PMID 32296183](https://pubmed.ncbi.nlm.nih.gov/32296183/).

Database provenance and functional literature are documented in the manifest and biological outputs. Author contributions and LLM assistance are disclosed in [assistance_log.md](assistance_log.md).

**Author:** Artem Zykov
