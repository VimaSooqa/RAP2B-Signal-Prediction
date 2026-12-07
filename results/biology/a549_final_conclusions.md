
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
to the expanded dataset. Statistical significance of the performance gain has
not been established.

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
