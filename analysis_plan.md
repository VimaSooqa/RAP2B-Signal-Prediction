# RAP2B interaction signal prediction — analysis plan

## 1. Aim and scope

The primary analysis uses the A549 sheet of Supplementary Table 2 from Kelly et al. (2020) to predict the recorded RAP2B prey signal from RAP1A, RAP1B and RAP2A measurements. The prediction unit is a prey gene–nucleotide-state pair. GDP and GTP are pooled for training, with state included as a predictor, and performance is also reported separately by state. RAP2C is not included. The target is the published log10 NSAF, not the abundance of RAP2B itself; no additional logarithmic transformation is applied.

This document describes the experimental design, methodological decisions and implemented analysis pipeline. It provides a retrospective record of the research methodology rather than a prospective preregistration. Extended statistical and biological
validation analyses are distinguished from the primary experimental design. The supplementary checks in sections 4–6 and the second validation stage in section 7 are post-hoc analyses, not prospective tests.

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

### Post-hoc robustness to cross-validation design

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

### Post-hoc statistical validation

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

### Post-hoc biological validation and candidate screening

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

## 7. Second post-hoc validation stage (f)

These analyses extend the original design retrospectively. Preserve the primary and extended modelling populations, existing predictions, hyperparameter grids and fold assignments. Do not select primary models or thresholds based on the supplementary results. The following subsections correspond to the final notebook.

### 7.1. Candidate selection and coverage (f.1–f.4)

- **f.1 — Known-partner coverage.** Extract human physical RAP2B associations from the frozen IntAct and BioGRID snapshots, excluding Kelly et al. (PMID 32727735), records without identifiable independent publications and negative IntAct interactions. Use explicit primary gene names or official BioGRID symbols; retain unresolved mappings, evidence identifiers and PMIDs. Count distinct mapped partners with raw and audited target measurements, valid target FDR, selection at q <= 0.05, eligibility for the four-bait selection universe, and complete/extended modelling eligibility separately by state. Export `a549_known_partner_recall.csv` and supporting evidence and gene-level tables. Database coverage is not a comprehensive ground truth for interaction sensitivity; lack of detection or selection is not evidence of absence.
- **f.2 — Conditional permutation test.** Within the complete-FDR universe of each nucleotide state, hold RAP2B selection labels fixed and independently permute each comparator's binary selection labels 1,000 times (seed 2027). Preserve the comparator selection counts and calculate the null distribution of the number of panel-only selections, Monte Carlo upper/lower-tail probabilities with the plus-one correction, and conditional frequencies for observed panel-only genes. Export `a549_only_selection_permutation.csv` and the permutation draws. This tests random alignment of selection labels, not the experimental noise model or a recalculation of published FDR from NSAF. Gene-specific frequencies are exploratory because candidates were selected post hoc.
- **f.3 — Family-sharing uncertainty.** At each existing FDR threshold and state, resample the RAP2B-selected genes with replacement 1,000 times (seed 2027) and calculate percentile-based 95% intervals for the family-shared fraction. Supplement these with exact Clopper–Pearson binomial intervals, especially for small denominators. The exact intervals assume independent Bernoulli observations; biological dependencies and data-dependent selection limit interpretation. Extend `a549_family_sharing_summary.csv` with both intervals.
- **f.4 — Background flags and selection scope.** Recalculate the exploratory high-BioPlex flag using thresholds 5%, 10% and 20%. For panel-only candidates, apply the threshold-dependent verdict rule while retaining the original integrated verdict; for other candidates, retain the original verdict. This is a sensitivity check of a specified rule, not a complete re-evaluation of every evidence source. Add the assessed non-panel bait counts, names and selection status at q <= 0.05 to `a549_final_biological_assessment.csv`; export `a549_verdict_threshold_sensitivity.csv`. Use RAP2B-only to mean selected only for RAP2B relative to the three comparators in the assessable four-bait panel. Non-panel selections are aggregated across available conditions and do not establish or exclude state-specific binding.

### 7.2. Statistical comparisons (f.5–f.9)

- **f.5 — Conditional median regression.** Fit linear quantile regression at tau = 0.5 with an intercept on the same held-out folds as the original complete and extended analyses. Fit scaling and, for extended data, median imputation only on outer-training rows. Use statsmodels QuantReg (maximum 10,000 iterations, tolerance 1e-8), with a linear-programming least-absolute-deviations fallback for non-convergence, cycling or non-finite coefficients. Verify identical held-out keys, fold assignments and observed targets against Ridge and the comparator median. Report MAE, Spearman correlation and R² in `a549_quantile_regression.csv`; retain predictions and solver information.
- **f.6 — Held-out R².** Calculate pooled out-of-fold R² for the four original methods in both modelling populations and separately for GDP and GTP. R² can be negative and is undefined for insufficient or constant observed values; it is predictive performance, not a causal proportion of signal explained. Add pooled R² columns to `a549_model_comparison.csv` and save `a549_oof_r2_by_state.csv`.
- **f.7 — Single-comparator Ridge.** Fit each RAP comparator separately, with the nucleotide-state indicator and without it, on the primary complete-case observations using the original nested folds and alpha grid. Report marginal Pearson/Spearman correlations and held-out metrics in `a549_single_comparator_metrics.csv`; retain tuning and prediction tables.
- **f.8 — Conditional sample-size planning.** Form paired loss differences (absolute Ridge error minus absolute median-baseline error) from the extended fixed out-of-fold predictions. Recenter to a planning effect of -0.017 while preserving gene clusters and their row counts. Use an approximate normal-theory sample-size calculation to construct a grid, then simulate 2,000 gene-cluster resamples per grid point (seed 2027) with a two-sided normal-reference test at alpha = 0.05 and target power 0.80. Report the first tested gene count attaining the target, expected gene-state rows and the simulated power at the observed sample size in `a549_sample_size_power.csv`. This is a conditional post-hoc planning estimate, not the exact minimum or prospective power of an independently retrained model.
- **f.9 — Extreme-point sensitivity.** On each fixed prediction table, rank observations by the larger of the two absolute errors and recalculate the paired MAE difference after removing each of the ten largest-error observations, the two largest together and each whole gene. Save `a549_outlier_sensitivity.csv` and `a549_leave_one_gene_out_error_sensitivity.csv`. Do not retrain the models or replace the primary performance estimates; this is a deletion diagnostic for the existing predictions.

### 7.3. Data coverage and background (f.10–f.14)

- **f.10 — Bait/state coverage.** Report raw and audited row and unique-gene counts, valid NSAF/FDR coverage and comparator missingness conditional on valid audited RAP2B signals, separately for each bait and state. Distinguish overlapping missing measurements from the sole missing comparator. Export `a549_bait_state_coverage.csv`.
- **f.11 — Signal scale.** Summarize mean, median and quartiles of log10 NSAF and the sum of back-transformed observed NSAF by bait/state in `a549_bait_scale_summary.csv`. The sum of observed NSAF is not a direct measure of acquisition depth. Evaluate a calibrated median baseline on both existing fold designs: subtract each comparator's training median, take the row-wise median of available centered signals, then add the training target median. Save `a549_centered_baseline_sensitivity.csv` and predictions. All calibration parameters are training-only.
- **f.12 — Excluded strong signals.** Rank the ten strongest valid audited RAP2B gene-state observations excluded from complete-case modelling, recording their available comparator count, missing comparators and published target FDR in `a549_top_excluded.csv`.
- **f.13 — Nucleotide-state contrasts.** Calculate GTP minus GDP for every audited gene with finite RAP2B measurements in both states, independent of comparator availability. Compare the mean, median and positive fraction with the paired complete-case subset. Calculate empirical midrank percentiles for the evidence candidates and plot the full distribution with the principal candidate contrasts. Save `a549_state_delta_distribution.csv`, `a549_state_delta_summary.csv` and the associated figure. Conclusions about a state contrast must specify the population: complete-case and all available paired target measurements can differ substantially. Paired contrasts are descriptive, not causal nucleotide-state effects; neither equal binding nor a GEF mechanism is established by these comparisons.
- **f.14 — Continuous background diagnostics.** Parse the pipe-delimited published `Background Values` into finite numerical values and summarize the median, 90th percentile and median absolute deviation. Compare background summaries and target-minus-background contrasts with complete and extended out-of-fold Ridge residuals using Pearson and Spearman correlations; attach original verdicts and a descriptive flag for observed signal exceeding the background 90th percentile. Save `a549_background_values_analysis.csv` and the correlation and candidate tables. This is diagnostic only: a full alternative integrated-verdict system is not fitted. Background values are used upstream in Kelly's scoring, so these checks are not independent biological confirmation.

### 7.4. Cell-context checks and alternative scoring (f.15–f.18)

- **f.15 — HEK293 model.** Fit a separate single-comparator Ridge model on eligible, unambiguous HEK293 RAP1B/RAP2B observations with unspecified nucleotide state, using the original five outer and three inner gene-grouped folds design and alpha grid. Compare with the training-mean and raw RAP1B-signal baselines using held-out MAE, Spearman correlation and R²; save `hek293_two_bait_model.csv` and tuning/predictions. This is a same-study assessment of the approach in a different cell context, not transfer of the fitted A549 model or independent external validation.
- **f.16 — Cross-context selection overlap.** At q <= 0.05, compare RAP2B-selected gene sets in A549 (GDP, GTP and either state) and HEK293. Report intersection, union and Jaccard index for full selected lists and jointly assessable genes, with a sensitivity analysis retaining HEK293 repeated records only when all records have valid FDR and requiring all to pass for selection. Save `a549_hek293_selection_overlap.csv`. Absence of an assessable measurement is not a negative interaction result.
- **f.17 — Empirical background-tail sensitivity analysis.** Replace the proposed SAINTexpress comparison with an exploratory nonparametric background-tail check. Supplementary Methods describe the SDS-PAGE fractionation, a panel of 116 other AP-MS experiments and the Renilla Luciferase control. The available Byonic tables in PRIDE PXD015485 contain spectral counts, but the verified cell-context, purification/fraction assignments and suitable negative-control mapping required for a defensible SAINTexpress run were not established. Do not infer replicate-level counts from normalized NSAF or use technical blanks as biological controls. For each valid audited RAP2B target observation with a nonempty finite background array, let m be its actual number of usable background values and k the count at least as large as the observed log10 NSAF. Calculate the one-sided empirical tail probability p = (k + 1)/(m + 1), including ties, and apply Benjamini–Hochberg correction separately within GDP and GTP. Compare empirical selection at q <= 0.05 with the published Kelly FDR among jointly assessable observations; record minimum attainable p, background counts, agreement and candidate-level results. Export `a549_empirical_background_comparison.csv`, `a549_empirical_background_summary.csv` and `a549_empirical_background_candidates.csv`. Finite background size limits p-value resolution; exchangeability with the target observations and independence/dependence conditions for formal FDR control are not established. The comparison reuses the background data used by Kelly and is therefore a sensitivity diagnostic, not independent confirmation, a validated FDR procedure under this design, or a SAINTexpress result. The original published FDR remains the primary selection criterion.
- **f.18 — GO/Reactome enrichment.** Define GDP, GTP and any-state queries of distinct audited RAP2B prey genes with valid signal and FDR <= 0.10. Use distinct genes with valid signal and valid FDR in the corresponding population as the custom background. Query g:Profiler for human GO Biological Process, Molecular Function, Cellular Component and Reactome categories, using an unordered query and g:SCS correction at 0.05 separately per query. Retain the exact POST payload, complete response, database version and retrieval metadata; name snapshots by a SHA-256 hash of the URL and payload. The notebook fetches a missing response via the API, caches it and registers its size and SHA-256 in `input_manifest.csv`, verifying prior entries before appending. Existing snapshots are reused and checked against the manifest; retain the updated API request log. Export `a549_pathway_enrichment_queries.json` and `a549_pathway_enrichment.csv`, distinguishing an empty result from an unavailable response. Report effective mapped query/background sizes where available. Overlapping enriched categories are not independent mechanisms, and functional enrichment does not establish direct binding or pathway activation.

- **f.19 — Consolidated conclusions.** Append a second-stage interpretation to the original generated `a549_final_conclusions.md`, using the calculated coverage, prediction metrics, paired state contrasts, empirical comparison and enrichment counts. Retain the original first-stage conclusions and explicitly delimit their population and selection scope. This is a reporting step, not an additional statistical test.

## 8. Reproducibility and interpretation

The authoritative implementation is `rap2b_analysis.ipynb`. Use the pinned packages in `requirements.txt`, input hashes in `input_manifest.csv`, and saved API snapshots. From the project root, run `python reproduce.py` after preparing the reference outputs and manifest as described in `README.md`. The script rebuilds the analysis in a fresh directory, checks input integrity and compares the generated outputs with the reference. Retain the successful reproduction log.

Automated checks cover source-row and key integrity, ambiguous duplicates, missing and non-finite targets, allowed feature names, gene separation, prediction coverage and one outer-test prediction per eligible observation and method. Record the full settings in `results/analysis_configuration.json` and `results/models/a549_model_configuration.json`; save actual gene assignments, tuning results, metrics, predictions, biological tables, figures and evidence cards under `results/` and `data/processed/`.

Interpret predictive performance as generalization to held-out prey genes within the processed A549 study. Gene grouping does not eliminate biological dependence between related proteins or members of the same complex. Discuss unequal state coverage, non-random missingness, background filtering, upstream processing and shared experimental conditions. Neither predictive performance nor large residuals establish direct binding, total protein abundance changes, effects of RAP2B variants or generalization to a new laboratory or cell context. The same-study HEK293 comparison is not independent external validation.

For the second post-hoc stage, retain the additional output tables and figures, freeze all g:Profiler snapshots in the manifest and preserve their exact bytes. Remove superseded SAINT placeholder outputs from the reference output set. Run the complete notebook in the pinned environment and repeat the clean-directory comparison after all new inputs are frozen. Do not declare the expanded analysis reproduced until a new successful execution log is available. The final notebook should require no live g:Profiler requests during a clean replay with the frozen inputs. Update the research report and assistance log to reflect the implemented methods and their limitations.
