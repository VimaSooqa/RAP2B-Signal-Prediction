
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
