# RAP2B prediction in A549: analysis plan

**Status:** retrospective written record of the assignment-specified design and implemented analysis, prepared after the initial notebook results. This file is not evidence that a dated plan existed before modelling. Preserve any genuine earlier plan separately if available.

## Data and scope
Use Kelly et al. (2020), Supplementary Table 2, sheet `A549`. Target bait RAP2B; comparators RAP1A, RAP1B and RAP2A only. Use published log10 NSAF without another transformation. The response is the prey signal in the RAP2B purification, not RAP2B abundance. The raw workbook qualifier values GDP and GTP are retained literally; other values are excluded as unresolved. Keep source workbook row numbers (header on row 1).

## Eligibility and exclusions
Exclude missing/blank prey identifiers, unresolved qualifiers, prey genes in the fixed Luciferase background list (A549 Luciferase prey with numeric FDR <= 0.10; this is the implemented analysis rule), the four bait genes, and all unresolved duplicate prey–bait–state keys. The notebook saves the background list and audit reasons. No averaging of ambiguous records. Distinct complete-case universes: U_ML requires a finite NSAF for all four baits; U_sel requires a valid FDR in [0,1] for all four. No FDR or target-signal threshold in ML eligibility. No missing-value replacement. Gene symbols serve as identifiers and grouping keys; accession mapping is recorded for evidence cards. A comprehensive synonym/identifier audit beyond blank identifiers is not documented in the submitted notebook.

## Prediction and validation
Pool GDP/GTP rows; state indicator GDP=0, GTP=1. X = x_RAP1A, x_RAP1B, x_RAP2A, state_indicator; y = y_RAP2B. Gene identifiers, row IDs and FDR are excluded from predictors. Use five outer and three inner GroupKFold splits by prey gene; all methods and feature sets use the same outer splits. GroupKFold is deterministic in a fixed software environment; save actual inner and outer assignments. Seed 2027 for stochastic operations (source-row sampling and random forest). Baselines: training target mean and row-wise median of the three comparator signals.

Primary model: StandardScaler then Ridge, alpha in order 0.1, 1, 10, 100. Comparison: RandomForestRegressor, 300 trees, random_state=2027, n_jobs=-1, search order (max_depth, min_samples_leaf) = (3,3), (3,10), (6,3), (6,10). Other settings are recorded by get_params() in the model configuration. Select minimum mean inner-validation MAE, first exact tie in search order. Refit on outer training rows and predict outer test rows. Fit scaler only within training. Keep Ridge primary regardless of outer scores.

Primary metric MAE, secondary Spearman rank correlation; report overall, per state and fold summaries. Undefined Spearman for constant predictions is explicit. Fold variation is descriptive, not independent biological uncertainty. Feature sets in fixed order: RAP2A + state; RAP2A + RAP1B + state; all three comparators + state. No change of eligible rows or splits.

## Biological analysis
Residual = observed - out-of-fold predicted log10 NSAF. FDR thresholds q <= 0.01, 0.05 (primary), 0.10. Within U_sel separately for GDP and GTP, report selection counts, comparator union, family-shared and RAP2B-only counts. Compare residuals with annotations on U_ML intersection U_sel. Select five unique genes in order: two largest positive residuals; two remaining family-shared at primary q with smallest absolute residual; one observed RAP2B case excluded for incomplete comparator coverage, ranked by descending observed signal. Ties GDP then GTP, then gene. Report shortfalls and use remaining eligible genes ranked by descending absolute residual if needed, stating actual category. Trace evidence to source rows, human UniProt records and underlying publications. Distinguish co-purification, functional association and direct binding; reuse of Kelly data is not independent confirmation.

## Reproducibility
Retain source file hash, pinned software versions, exact gene assignments, outputs and assistance log. Clean-run verification must compare with the retained original results before declaring reproduction successful. Do not select different splits or model settings on the basis of outer-test performance.
