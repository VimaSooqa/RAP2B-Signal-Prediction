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
- **f.2 — Перемешивание готовых отборов.** For each state, fix the RAP2B selection labels and independently permute each comparator’s calls among genes with valid FDR for all four baits. Preserve each marginal count. Save panel-only counts, plus-one upper and lower tails and conditional frequencies for observed panel-only genes in `a549_only_selection_permutation.csv` and `a549_only_selection_permutation_draws.csv`.
- **f.2 — Numerical signal permutation.** For each observation, use the median of the background log10 values and 1.48 times their median absolute deviation. Compute the upper normal tail of the standardized signal and adjust by Benjamini–Hochberg (BH) separately for each original bait and state. Before shuffling, require agreement with every published q within 1e-10 and identical decisions at q ≤ 0.05. Save `a549_kelly_fdr_reconstruction.csv`. Within each bait and state independently shuffle finite audited prey signals, including RAP2B. Keep missing entries and background arrays in place. Excluded rows retain their original signals in the BH family. Recompute the full q vectors and all four selection calls on every draw. Count RAP2B-only genes on the fixed complete-FDR panel. Record CTNNA1 and ANXA1 indicators, leaving unavailable cases missing. Report both unconditional frequencies per 1,000 draws and frequencies conditional on RAP2B selection. Save `a549_signal_selection_permutation.csv` and `a549_signal_selection_permutation_draws.csv`. Both tests use 1,000 draws per state and separate NumPy generators initialized with seed 2027. The simulations address different null hypotheses. Post-hoc gene frequencies do not model instrument error or estimate candidate FDR.
- **f.3 — Family-sharing uncertainty.** At each existing FDR threshold and state, resample the RAP2B-selected genes with replacement 1,000 times (seed 2027) and calculate percentile-based 95% intervals for the family-shared fraction. Supplement these with exact Clopper–Pearson binomial intervals, especially for small denominators. The exact intervals assume independent Bernoulli observations; biological dependencies and data-dependent selection limit interpretation. Extend `a549_family_sharing_summary.csv` with both intervals.
- **f.4 — Background flags and selection scope.** Recalculate the exploratory high-BioPlex flag using thresholds 5%, 10% and 20%. For panel-only candidates, apply the threshold-dependent verdict rule while retaining the original integrated verdict; for other candidates, retain the original verdict. This is a sensitivity check of a specified rule, not a complete re-evaluation of every evidence source. Add the assessed non-panel bait counts, names and selection status at q <= 0.05 to `a549_final_biological_assessment.csv`; export `a549_verdict_threshold_sensitivity.csv`. Use RAP2B-only to mean selected only for RAP2B relative to the three comparators in the assessable four-bait panel. Non-panel selections are aggregated across available conditions and do not establish or exclude state-specific binding.

### 7.2. Statistical comparisons (f.5–f.9)

- **f.5 — Conditional median regression.** Fit linear quantile regression at tau = 0.5 with an intercept on the same held-out folds as the original complete and extended analyses. Fit scaling and, for extended data, median imputation only on outer-training rows. Use statsmodels QuantReg (maximum 10,000 iterations, tolerance 1e-8), with a linear-programming least-absolute-deviations fallback for non-convergence, cycling or non-finite coefficients. Verify identical held-out keys, fold assignments and observed targets against Ridge and the comparator median. Report MAE, Spearman correlation and R² in `a549_quantile_regression.csv`; retain predictions and solver information.
- **f.6 — Held-out R².** For the four original methods and the fitted median regression in f.5, reuse out-of-fold observations and predictions without refitting. Compute 1 − SSE/SST pooled and within each state, centering SST on that subset’s observed mean. Report undefined values for insufficient or constant targets. For median regression use 98 GDP and 36 GTP rows in complete cases, 224 GDP and 357 GTP rows in extended data. Export `a549_oof_r2_by_state.csv` and add a median regression row and pooled and state-specific R² columns to `a549_model_comparison.csv`.
- **f.7 — Single-comparator Ridge.** Fit each RAP comparator separately, with the nucleotide-state indicator and without it, on the primary complete-case observations using the original nested folds and alpha grid. Report marginal Pearson/Spearman correlations and held-out metrics in `a549_single_comparator_metrics.csv`; retain tuning and prediction tables.
- **f.8 — Conditional sample-size planning.** Form paired loss differences (absolute Ridge error minus absolute median-baseline error) from the extended fixed out-of-fold predictions. Recenter to a planning effect of -0.017 while preserving gene clusters and their row counts. Use an approximate normal-theory sample-size calculation to construct a grid, then simulate 2,000 gene-cluster resamples per grid point (seed 2027) with a two-sided normal-reference test at alpha = 0.05 and target power 0.80. Report the first tested gene count attaining the target, expected gene-state rows and the simulated power at the observed sample size in `a549_sample_size_power.csv`. This is a conditional post-hoc planning estimate, not the exact minimum or prospective power of an independently retrained model.
- **f.9 — Extreme-point sensitivity.** Retain individual deletions, removal of both largest errors and whole-gene checks in `a549_outlier_sensitivity.csv` and `a549_leave_one_gene_out_error_sensitivity.csv`. For cumulative deletion, use the fixed predictions of Ridge and the comparator median. Rank each dataset once by decreasing maximum of their two absolute errors, breaking ties by ascending gene then state. For k = 0,…,10 remove the first k observations and compute both MAEs on the identical remaining rows. Export the last removed gene and state, retained count, both errors, difference and winner in `a549_cumulative_outlier_sensitivity.csv`. Plot the difference in `a549_cumulative_outlier_sensitivity.png`. Negative values favor Ridge. Each dataset pools its own gene–state rows for this diagnostic. Never refit during deletion.

### 7.3. Data coverage and background (f.10–f.14)

- **f.10 — Bait/state coverage.** Report raw and audited row and unique-gene counts, valid NSAF/FDR coverage and comparator missingness conditional on valid audited RAP2B signals, separately for each bait and state. Distinguish overlapping missing measurements from the sole missing comparator. Export `a549_bait_state_coverage.csv`.
- **f.11 — Signal scale.** Summarize mean, median and quartiles of log10 NSAF and the sum of back-transformed observed NSAF by bait/state in `a549_bait_scale_summary.csv`. The sum of observed NSAF is not a direct measure of acquisition depth. Evaluate a calibrated median baseline on both existing fold designs: subtract each comparator's training median, take the row-wise median of available centered signals, then add the training target median. Save `a549_centered_baseline_sensitivity.csv` and predictions. All calibration parameters are training-only.
- **f.12 — Excluded strong signals.** Rank the ten strongest valid audited RAP2B gene-state observations excluded from complete-case modelling, recording their available comparator count, missing comparators and published target FDR in `a549_top_excluded.csv`.
- **f.13 — Nucleotide-state contrasts.** Calculate GTP minus GDP for every audited gene with finite RAP2B measurements in both states, independent of comparator availability. Compare the mean, median and positive fraction with the paired complete-case subset. Calculate empirical midrank percentiles for the evidence candidates and plot the full distribution with the principal candidate contrasts. Save `a549_state_delta_distribution.csv`, `a549_state_delta_summary.csv` and the associated figure. Conclusions about a state contrast must specify the population: complete-case and all available paired target measurements can differ substantially. Paired contrasts are descriptive, not causal nucleotide-state effects; neither equal binding nor a GEF mechanism is established by these comparisons.
- **f.14 — Continuous background and state decisions.** Apply one exploratory rule to all eight candidates separately in GDP and GTP. Establish the starting state label from the integrated verdict when target q ≤ 0.05. Otherwise use “Not supported at primary FDR” for valid q above the threshold and insufficient evidence for missing q. Parse finite entries of each row’s published `Background Values`. Subtract their linearly interpolated 90th percentile from the observed log10 NSAF. A positive difference keeps the starting category. A zero or negative difference gives “Background-limited evidence” with no specificity conclusion. Missing signal or background gives insufficient evidence. Save the original gene verdict, state labels before and after the rule, contrast and change flag in `a549_continuous_background_verdict_sensitivity.csv`. Retain the median, MAD, q90 and residual correlations in the existing background tables. Published scoring already uses these backgrounds. Exceeding q90 cannot upgrade evidence or prove interaction.

### 7.4. Cell-context checks and alternative scoring (f.15–f.18)

- **f.15 — HEK293 model.** Fit a separate single-comparator Ridge model on eligible, unambiguous HEK293 RAP1B/RAP2B observations with unspecified nucleotide state, using the original five outer and three inner gene-grouped folds design and alpha grid. Compare with the training-mean and raw RAP1B-signal baselines using held-out MAE, Spearman correlation and R²; save `hek293_two_bait_model.csv` and tuning/predictions. This is a same-study assessment of the approach in a different cell context, not transfer of the fitted A549 model or independent external validation.
- **f.16 — Cross-context selection overlap.** At q <= 0.05, compare RAP2B-selected gene sets in A549 (GDP, GTP and either state) and HEK293. Report intersection, union and Jaccard index for full selected lists and jointly assessable genes, with a sensitivity analysis retaining HEK293 repeated records only when all records have valid FDR and requiring all to pass for selection. Save `a549_hek293_selection_overlap.csv`. Absence of an assessable measurement is not a negative interaction result.
- **f.17a — Empirical background tails.** For each audited target, let m be the number of finite background values and k the count at least as large as the observed log10 NSAF. Calculate p = (k + 1)/(m + 1), including ties, and apply BH separately in GDP and GTP. Compare q ≤ 0.05 with the published FDR among jointly assessable observations. Export comparison, summary and candidate tables under `a549_empirical_background_*`. The minimum p is 1/117 for 116 background entries. Exchangeability is unverified.
- **f.17b — Exploratory SAINTexpress-int 3.6.** Work separately within each state. Fit all RAP2B observations in A549 Supplementary Table 2 before applying exclusions, then compare the reported BFDR ≤ 0.05 with Kelly q ≤ 0.05 on the same audited rows. The fit includes one summarized test per state. Convert both test and background log10 NSAF values to positive linear proxies using 10 raised to the reported value. Represent each prey by its gene symbol, using 0 for the unused length field in INT mode. Populate 116 reference slots in the order supplied for each gene. Run the native Windows engine with `-L116 -R1` and no network prior. Read the printed AvgP, SaintScore and BFDR. A displayed 0.000 reflects output precision. Retain all eight candidates by state, with missing measurements left blank.
- **f.17b — Sensitivity and scope.** In each state repeat the run after independently permuting background positions within each gene (NumPy seed 2027). Compare all printed scores and BFDR by gene. Also refit using only retained records to test dependence on exclusion timing. These checks are retrospective. Flag states with no discrimination at the cutoff. Archive the six native outputs, logs and 18 input digests in `data/saint_int_3_6.zip`. Save `a549_saint_int_comparison.csv`, `a549_saint_int_summary.csv` and `a549_saint_int_candidates.csv`. Section f.17 can replay the archive or execute the verified binary and check all six outputs.
- **Limitations of f.17.** Both diagnostics reuse Kelly backgrounds. The NSAF proxy differs from measured MS1 intensities, and the 116 positions do not establish matched replicate identities. A single Renilla Luciferase control cannot estimate between-control variance. The [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD015485) describes gel fractionation and multiple cell contexts. The mapping of spectral counts to A549 purifications and suitable controls remains unresolved. Do not treat gel slices as biological replicates or technical blanks as biological controls. SAINTexpress-spc was not run. The primary Kelly FDR and integrated evidence categories are unchanged.
- **f.18 — GO/Reactome enrichment.** Define GDP, GTP and any-state queries of distinct audited RAP2B prey genes with valid signal and FDR <= 0.10. Use distinct genes with valid signal and valid FDR in the corresponding population as the custom background. Query g:Profiler for human GO Biological Process, Molecular Function, Cellular Component and Reactome categories, using an unordered query and g:SCS correction at 0.05 separately per query. Retain the exact POST payload, complete response, database version and retrieval metadata; name snapshots by a SHA-256 hash of the URL and payload. The notebook fetches a missing response via the API, caches it and registers its size and SHA-256 in `input_manifest.csv`, verifying prior entries before appending. Existing snapshots are reused and checked against the manifest; retain the updated API request log. Export `a549_pathway_enrichment_queries.json` and `a549_pathway_enrichment.csv`, distinguishing an empty result from an unavailable response. Report effective mapped query/background sizes where available. Overlapping enriched categories are not independent mechanisms, and functional enrichment does not establish direct binding or pathway activation.

- **f.19 — Consolidated conclusions.** Append a second-stage interpretation to the original generated `a549_final_conclusions.md`, using the calculated coverage, prediction metrics, paired state contrasts, empirical comparison and enrichment counts. Retain the original first-stage conclusions and explicitly delimit their population and selection scope. This is a reporting step, not an additional statistical test.

## 8. Reproducibility and interpretation

The authoritative implementation is `rap2b_analysis.ipynb`. Use the pinned packages in `requirements.txt`, input hashes in `input_manifest.csv`, and saved API snapshots. From the project root, run `python reproduce.py` after preparing the reference outputs and manifest as described in `README.md`. The script rebuilds the analysis in a fresh directory, checks input integrity and compares the generated outputs with the reference. Retain the successful reproduction log.

Automated checks cover source-row and key integrity, ambiguous duplicates, missing and non-finite targets, allowed feature names, gene separation, prediction coverage and one outer-test prediction per eligible observation and method. Record the full settings in `results/analysis_configuration.json` and `results/models/a549_model_configuration.json`; save actual gene assignments, tuning results, metrics, predictions, biological tables, figures and evidence cards under `results/` and `data/processed/`.

Interpret predictive performance as generalization to held-out prey genes within the processed A549 study. Gene grouping does not eliminate biological dependence between related proteins or members of the same complex. Discuss unequal state coverage, non-random missingness, background filtering, upstream processing and shared experimental conditions. Neither predictive performance nor large residuals establish direct binding, total protein abundance changes, effects of RAP2B variants or generalization to a new laboratory or cell context. The same-study HEK293 comparison is not independent external validation.

Retain the frozen g:Profiler snapshots and other manifest entries for offline replay. The required outputs include both permutation tests and draws, the q reconstruction, median predictions and R² summaries, cumulative deletion results and plot, state decisions and empirical background outputs. Archive the log only after the clean-directory comparison succeeds.
