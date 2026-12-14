
#### Prediction and sensitivity to missing measurements

Ridge achieved an out-of-fold MAE of 0.2896 and Spearman correlation of
0.7574. The comparator-median baseline
achieved an MAE of 0.2897, indicating that a simple family-based
baseline captures much of the predictive information on complete cases.

Only 134 of 2953 original gene–state pairs were eligible for
primary modelling. Among 1495 observations with a valid RAP2B target,
8.96% satisfied the complete-case criteria. The
missingness analysis identified systematic differences in inclusion associated
with signal intensity and nucleotide state. Relaxing the comparator requirement
expanded the dataset to 581 observations (4.34 times
as many). Ridge MAE was 0.2507, versus 0.2675
for the comparator median, a descriptive reduction of 6.27%.
Thus, the near-equivalence observed on complete cases does not fully generalise
to the expanded dataset. The original comparison was descriptive; conditional bootstrap and repeated-split results are reported below.

#### Biological findings

At q = 0.05, within the complete-FDR selection universe, RAP2B shared
80.0% of its selected observations in GDP and 66.7% in GTP
with at least one comparator. CTNNA1 (GDP) and ANXA1 (GTP) were RAP2B-only at
this cutoff, but both became family-shared at the more permissive threshold.

- **RAP1GDS1 — Robust family-shared association.** Supported by independent curated evidence
  (PMID 32296183), a filtered BioPlex association with
  RAP2A, and
  2/2 selected RAP2B
  records in the HEK293 concordance analysis. The evidence supports a robust
  association shared with related proteins, not exclusive RAP2B specificity.
- **CTNNA1 — Potential nonspecific detection.** Detected with 3,112
  non-RAP baits before BioPlex filtering (30.74%), compared
  with 5 filtered interactions. Independent RAP2B evidence
  was not retrieved and HEK293 measurements were unavailable. Frequent detection
  weakens the specificity hypothesis, but does not prove contamination.
- **ANXA1 — Provisional RAP2B-only candidate, unconfirmed.** Less frequently detected in unfiltered BioPlex
  (2.25%), but independent RAP2B evidence was not retrieved
  and 0/2 available RAP2B
  records passed the primary threshold in HEK293. It remains an unconfirmed
  state-specific A549 selection result, not a proven unique partner.

The CCLE analysis included 1266 observations for
892 genes. The association between normalized
expression and RAP2B signal, adjusted for state, was not statistically significant
(p = 8.074e-01). The full model
explained 5.43% of the signal variation. Relative CCLE
expression does not quantify absolute protein abundance, which remains a
possible alternative explanation.

#### Limitations and conclusion

The main limitations are systematic differences in selection, incomplete
comparator coverage, threshold-sensitive classifications, ambiguous protein
identification, and differences between cell lines and experimental methods.
HEK293 lacks nucleotide-state annotations and a Luciferase control; its repeated
records are not established independent replicates. The literature search is
limited by the available databases and identifiers. AP-MS associations and
positive model residuals do not establish direct binding or functional activation.

Overall, related RAP measurements predict RAP2B signal reasonably well within the
evaluated samples. The biological evidence identifies RAP1GDS1 as a robust shared
association, raises concern about nonspecific CTNNA1 detection, and leaves ANXA1
unconfirmed. **No candidate is conclusively established as a unique RAP2B-specific
interaction partner.**

#### Supplementary validation after review

Extended-data paired gene bootstrap (1000 draws): Ridge minus median MAE
= -0.01677, conditional 95% percentile interval
[-0.02847, -0.00606]; the interval favors Ridge for these fixed OOF predictions.
This does not account for complete retraining uncertainty or all biological dependence.
Ridge beats median in 7/10 complete-case
and 10/10 extended-data shuffled grouped splits.
Manual family-grouped Ridge MAE = 0.2868 (complete) and
0.2498 (extended), compared with original gene-grouped
references 0.2896 and 0.2507. This limited control does not eliminate all homology or complex dependence.

Ridge residual–observed Pearson r=0.6118, Spearman rho=0.5924.
Large residuals may track signal strength and must not be interpreted as unique interactions.
RAP1GDS1 contrast=-0.4424,
CTNNA1=-0.4503,
ANXA1=+0.9615 log10 NSAF.
RAP1GDS1/SmgGDS regulates multiple small GTPases including RAP1A/RAP1B (PMID
[1549351](https://pubmed.ncbi.nlm.nih.gov/1549351/),
[11948427](https://pubmed.ncbi.nlm.nih.gov/11948427/)); this is mechanistically compatible with a shared association, but does not demonstrate equal nucleotide-state binding or RAP2B exchange.

Kelly et al. ([PMID 32727735](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/), Fig. 3)
describe overlapping RAS/RAP effectors, preferential RAP2-family associations with RADIL,
RALGEFs and RIN-family proteins, and membrane-associated signaling and trafficking.
CTNNA1 and ANXA1 fit broad adhesion/membrane biology, consistent with the thematic context
of RAP signaling, not independent validation of specific RAP2B binding. The same source
supplied our data; concordance with it cannot be claimed as external validation.
The manual identification screen flags 5/336
target-selected genes (q≤0.10) for possible family/identifier issues. Actual peptide ambiguity is unverified.

#### Practical screening protocol

For a new gene-state observation with all four measurements, use the median of RAP1A,
RAP1B and RAP2A as expected RAP2B. Flag |observed − expected| > 0.5 log10 NSAF
for manual review (complete-case median-residual Q75=0.389,
Q90=0.657). If its unfiltered BioPlex non-RAP detection frequency
exceeds 10%, deprioritize it as potentially nonspecific; among eight investigated candidates,
the 90th percentile is 10.8%.
These illustrative thresholds are not validated classifiers. If signal or background data
are unavailable, label the observation as not assessable or requiring review rather than
assume zero. Review FDR, GDP/GTP contrasts, protein identity, and independent evidence
before advancing any candidate. The extended-data Ridge advantage does not negate the
simplicity of the median for complete-case screening. The BioPlex frequencies must be
obtained for new genes; the existing candidate-only table is insufficient for arbitrary inputs.

#### Second post-hoc validation stage

Of 51 independently reported mapped partners, only
11 GDP and 7 GTP partners
have valid audited target measurements; 2 and
2 pass the primary FDR cutoff. Non-confirmation is not evidence of absence.
Panel-only selection is defined relative to the three RAP comparators in the assessable four-bait panel.
CTNNA1 and ANXA1 are also selected for non-panel baits in available conditions, so exclusivity is not established.
Conditional selection-label permutations and the numerical signal permutation with reconstructed Kelly FDR address different null models. The latter preserves missing cells and keeps excluded records fixed in the original bait-state BH families. Wide family-sharing intervals limit the specificity interpretation.
The reconstructed Kelly procedure uses the median and 1.48 times the MAD of published log10 background values, a one-sided normal tail, and BH correction within each original bait-state family. The numerical permutation averages 1.092 GDP and 0.393 GTP panel-only selections, with upper-tail Monte Carlo p-values 0.689 and 0.335. These conditional null simulations are not a model of instrument noise.

Median regression MAE is 0.2985 on complete cases and
0.2502 on extended cases. Ridge achieves held-out R²
of 0.6163 and 0.5859.
Median regression R² by GDP/GTP is 0.5673/0.6039 on complete cases and 0.5834/0.5728 on extended cases. RAP2A is the strongest individual comparator; conditional power and deletion diagnostics are not independent validation. The cumulative deletion test removes 0–10 observations in a fixed order of the larger paired absolute error; both methods are compared on the identical remaining rows. Across these deletions, extended-data MAE differences range from -0.0168 to -0.0151, compared with -0.0014 to +0.0085 on complete cases.

The RAP2B paired mean GTP–GDP contrast is -0.1822 among
31 complete-case genes, but +0.2127 among
437 genes with both valid audited target measurements, with
70.94% positive contrasts. The complete-case conclusion cannot be generalized to all paired genes.
These observational contrasts do not establish causal nucleotide-state effects or GEF activity.

The HEK293 model is fitted separately and has weaker predictive performance; it does not demonstrate transfer
of the trained A549 model. The continuous-background sensitivity rule is applied separately by state: an observed signal at or below its background 90th percentile is classified as background-limited, missing evidence is unassessable, and a positive contrast does not upgrade the original state-level verdict. This is exploratory and not independent confirmation. The rule changes 3 of 16 candidate-state classifications relative to the state-level starting categories.
SAINTexpress-int 3.6 used linear NSAF as a proxy for intensity and 116 background entries per gene. At reported BFDR ≤ 0.05, 3/767 audited GDP and 728/728 audited GTP rows passed. All GTP rows passed, so this threshold cannot prioritize ANXA1. CTNNA1 GDP did not pass. These exploratory scores lack verified matched controls and replicate-level measurements. SAINTexpress-spc was not run.
The alternative empirical background-tail diagnostic yields 0 GDP and
0 GTP selections after BH correction at the primary cutoff.
Finite background size and unverified exchangeability limit this diagnostic; it is not SAINT or independent confirmation.
The published FDR remains the primary selection criterion.

g:Profiler returned 0 GDP,
1 GTP and
6 any-state significant terms.
The returned terms support membrane-associated cellular components, not direct binding or pathway activation.
RAP1GDS1 remains the best-supported family-shared association, CTNNA1 has substantial background evidence,
and ANXA1 remains provisional. No unique direct RAP2B interaction has been established.
