# RAP2B interaction signal prediction — analysis plan

## 1. Aim and scope

The primary analysis uses the A549 sheet of Supplementary Table 2 from Kelly et al. (2020) to predict the recorded RAP2B prey signal from RAP1A, RAP1B and RAP2A measurements. The prediction unit is a prey gene–nucleotide-state pair. GDP and GTP are pooled for training, with state included as a predictor, and performance is also reported separately by state. RAP2C is not included. The target is the published log10 NSAF, not the abundance of RAP2B itself; no additional logarithmic transformation is applied.

This document describes the experimental design, methodological decisions and implemented analysis pipeline. It provides a retrospective record of the research methodology rather than a prospective preregistration. Extended statistical and biological
validation analyses are distinguished from the primary experimental design.

## 2. Data audit and eligibility (a)

- Preserve the original workbook and external input snapshots under `data/raw/`; document their sources, access dates and SHA-256 hashes in `input_manifest.csv`.
- Use the published `Bait`, `Prey`, `Qualifier`, `NSAF` and `FDR` fields. The A549 qualifier labels `GDP` and `GTP` are used directly; unresolved states are excluded. Retain the sheet context and original Excel row number (zero-based imported row index plus two).
- Construct a fixed Luciferase exclusion list from A549 control records with FDR <= 0.10. Exclude these prey genes, the four panel bait genes, missing prey identifiers and unresolved states. Exclude all ambiguous duplicate prey–state–bait records rather than choosing an arbitrary measurement.
- Report all audit categories, including zero counts. Treat non-finite NSAF and FDR outside [0, 1] as unassessable. Never substitute zero for a missing measurement.
- Define the modelling universe U_ML separately by state as gene–state pairs with finite NSAF for all four panel proteins. Define the descriptive selection universe U_sel independently as pairs with valid FDR for all four proteins.
- Export audited records, modelling and annotation tables, the background exclusion list and coverage summaries. Assess complete-case eligibility among observations with valid RAP2B signal using signal intensity and nucleotide state in a binomial regression with gene-clustered standard errors.

### Protein identification sensitivity

Screen RAP2B-selected genes at q <= 0.10 for potential
protein identification ambiguity associated with related
protein families and shared sequences. Record the flagged
genes and their proportion among selected genes.

This manual screen identifies potential risks rather than
confirmed peptide-level ambiguity.

## 3. Prediction task and validation (b)

| Variable | Definition |
|---|---|
| `x_RAP1A` | Published RAP1A log10 NSAF for the same prey and state |
| `x_RAP1B` | Published RAP1B log10 NSAF for the same prey and state |
| `x_RAP2A` | Published RAP2A log10 NSAF for the same prey and state |
| `state_indicator` | GDP = 0; GTP = 1 |
| `y_RAP2B` | Published RAP2B log10 NSAF for the same prey and state |
| `gene` | Grouping identifier, not a predictor |

FDR, target-derived quantities, gene identifiers and source-row identifiers are not model features.

Use five outer GroupKFold splits and three inner GroupKFold splits within each outer training partition. Group by prey gene so that GDP and GTP measurements of a gene cannot cross training and test boundaries. The GroupKFold splits use the deterministic default (no shuffling). Use seed 2027 for stochastic modelling and other randomized operations. Save the actual assignments in `results/validation/a549_outer_folds.csv` and `results/validation/a549_inner_folds.csv`.

Evaluate two baselines: the mean RAP2B target in the outer training partition, and the per-observation median of the comparator signals. Use identical eligible observations and outer folds for all primary methods.

## 4. Models and evaluation (c)

| Model | Fixed configuration | Search space (in order) |
|---|---|---|
| Ridge (primary) | StandardScaler followed by Ridge; scaling fitted only on training data | alpha = 0.1, 1, 10, 100 |
| Random Forest (comparison) | 300 trees; random_state = 2027; n_jobs = 1 in the final reproducibility-tested version | max_depth = 3, 6; min_samples_leaf = 3, 10 (depth first, then leaf size) |

For each outer fold, select the configuration with the smallest mean inner-validation MAE. Retain the first configuration in the stated search order if scores tie. Refit the selected pipeline on the full outer training partition and predict the outer test partition exactly once. Never use outer test targets for tuning or preprocessing.

Report pooled out-of-fold MAE and Spearman rank correlation, fold-level metrics and state-specific performance. Report undefined correlations as such when predictions or observations are constant. Export model settings, tuning results, out-of-fold predictions, comparison tables and observed-versus-predicted figures. The primary metric is MAE; improvement over either baseline is an empirical question, not a requirement.

### Robustness to cross-validation design

Repeat nested gene-grouped cross-validation ten times
using shuffled GroupKFold splits with seeds 2027–2036.

Compare Ridge and the comparator-median baseline across
the repeated partitions. Record the number of splits
in which Ridge achieves a lower MAE.

As an additional control, group selected related proteins
into common family-level groups in both outer and inner
cross-validation.

Preserve the original deterministic splits as the primary
evaluation design.

## 5. Comparator feature analysis and sensitivity (d)

For the primary Ridge pipeline, evaluate the assignment-defined feature sets in this order:

1. RAP2A and state.
2. RAP2A, RAP1B and state.
3. RAP1A, RAP1B, RAP2A and state.

Keep the original complete-case rows, outer folds and training-only hyperparameter selection unchanged. Plot out-of-fold MAE against the number of comparator proteins and report paired fold-level MAE differences. State is included throughout and is not counted as a comparator.

As a separate sensitivity analysis, retain observations with a finite RAP2B target and at least two finite comparator signals. Preserve original outer gene assignments and assign newly eligible genes deterministically to balance fold row counts. Use grouped inner validation. Fit median imputation only on training partitions; apply scaling within the Ridge pipeline. Evaluate both models and both baselines, reporting results for complete cases, newly included cases and the extended dataset, including state-specific performance. Keep the primary FDR selection universe unchanged; unavailable comparator measurements are not evidence of absence.

### Additional statistical validation

Calculate Pearson and Spearman correlation matrices for
the four RAP signals. Compare pooled nucleotide-state
means with paired within-gene GDP/GTP contrasts.

Estimate uncertainty in the MAE difference between Ridge
and the comparator-median baseline using 1,000 paired
gene-level bootstrap replicates with seed 2027.

Calculate percentile-based 95% bootstrap intervals for
both the complete-case and extended datasets.

Repeat the shuffled and family-grouped validation
experiments on the extended dataset.

Bootstrap intervals are conditional on the saved
out-of-fold predictions and do not capture all sources
of model-training uncertainty.

## 6. Biological interpretation (e)

Calculate Ridge out-of-fold residuals as observed minus predicted log10 NSAF. A positive residual is an underprediction, not a specificity score or a significance test.

Use the published FDR values descriptively with primary cutoff q <= 0.05 and sensitivity cutoffs q <= 0.01 and q <= 0.10. For each state and cutoff, calculate RAP2B selected-set size, overlap with the union of comparator selections and RAP2B-only selected observations within U_sel. Use the intersection of U_ML and U_sel for comparisons with model residuals. Report denominators and gene names.

Select five distinct original evidence-card genes in the assignment-defined order: two largest positive residuals, two remaining family-shared selected examples with the smallest absolute residuals at the primary cutoff, and one observed RAP2B example with incomplete comparator coverage ranked by decreasing RAP2B signal. Resolve ranking ties by GDP before GTP, then gene name. Document shortfalls and any fallback selections. Add separate cards for the principal robust family-shared and primary-cutoff RAP2B-only candidates identified during the biological follow-up.

Map candidate symbols to reviewed human UniProt records where possible, retain accession or mapping status, and trace literature evidence to PubMed publications. Preserve the API responses and request log. Report source rows, state-specific measurements, predictions, residuals, FDR classifications and the strength and limitations of each candidate's evidence.

The extended biological validation framework comprises:

- A549 background: count distinct measured and selected non-panel baits, with Luciferase considered separately; examine sensitivity to FDR cutoffs.
- CCLE/DepMap: relate normalized A549 protein expression to RAP2B signal using state-specific correlations and OLS adjusted for nucleotide state with gene-clustered standard errors. Exclude ambiguous gene mappings. Normalized expression is not an absolute abundance measurement.
- BioPlex HEK293T: count distinct non-panel, non-self baits with positive unfiltered average APSM and filtered directed interactions; use the unfiltered bait universe for the detection-frequency denominator.
- IntAct/BioGRID: identify RAP2B associations with candidates and trace qualifying evidence to unique publications independent of Kelly et al. (2020). Distinguish physical association from functional evidence and direct binding.
- HEK293: compare the available same-study RAP2B and RAP1B records without assuming GDP/GTP state labels or imputing absent comparator baits. Exclude ambiguous duplicates from primary panel comparisons and report raw-record FDR concordance separately without treating duplicates as independent replicates.
- Integrate these checks with missingness and the extended-coverage model sensitivity analysis. Produce an evidence table and eight integrated cards. Distinguish family sharing, possible nonspecific detection, provisional RAP2B-only selection and insufficient evidence.

### Additional biological validation and candidate screening

- Calculate Pearson and Spearman correlations between
  observed RAP2B signals and prediction residuals.
- Plot observed signals against residuals with a trend line.
- Calculate GTP minus GDP contrasts for candidates with
  both measurements and compare them with expected
  biological directions.
- Investigate unresolved identifiers, including LOC102724334,
  using reviewed human UniProt records.
- Summarize the five biological validation checks using
  an integrated candidate evidence heatmap.
- Compare candidate functions with the biological pathways
  discussed by Kelly et al. (2020).
- Develop an exploratory screening procedure based on
  comparator-median residuals and BioPlex detection
  frequencies, using approximate thresholds of 0.5
  log10 NSAF units and 10%, respectively.

These thresholds are exploratory and are not calibrated
statistical or biological specificity criteria.

These additional analyses extend the primary experimental
design to assess statistical robustness, biological
plausibility and practical applicability.

## 7. Reproducibility and interpretation (f)

The authoritative implementation is `rap2b_analysis.ipynb`. Use the pinned packages in `requirements.txt`, input hashes in `input_manifest.csv`, and saved API snapshots. From the project root, run `python reproduce.py` after preparing the reference outputs and manifest as described in `README.md`. The script rebuilds the analysis in a fresh directory, checks input integrity and compares the generated outputs with the reference. Retain the successful reproduction log.

Automated checks cover source-row and key integrity, ambiguous duplicates, missing and non-finite targets, allowed feature names, gene separation, prediction coverage and one outer-test prediction per eligible observation and method. Record the full settings in `results/analysis_configuration.json` and `results/models/a549_model_configuration.json`; save actual gene assignments, tuning results, metrics, predictions, biological tables, figures and evidence cards under `results/` and `data/processed/`.

Interpret predictive performance as generalization to held-out prey genes within the processed A549 study. Gene grouping does not eliminate biological dependence between related proteins or members of the same complex. Discuss unequal state coverage, non-random missingness, background filtering, upstream processing and shared experimental conditions. Neither predictive performance nor large residuals establish direct binding, total protein abundance changes, effects of RAP2B variants or generalization to a new laboratory or cell context. The same-study HEK293 comparison is not independent external validation.
