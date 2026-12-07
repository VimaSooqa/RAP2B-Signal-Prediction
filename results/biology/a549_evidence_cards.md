##### Evidence card 1: CALML5

**Protein:** Calmodulin-like protein 5 · **UniProt:** [Q9NZT1](https://www.uniprot.org/uniprotkb/Q9NZT1/entry) (Exact reviewed human gene match)  
**Selected state:** GDP · **Category:** Largest positive residual

**GDP/GTP comparison (log10 NSAF)**

| State | Observed | Predicted | Residual | Selection status |
| --- | --- | --- | --- | --- |
| GDP | -1.3179 | -2.2582 | 0.9403 | RAP2B not selected |
| GTP | -2.2620 | -2.2849 | 0.0228 | RAP2B not selected |

Observed GTP − GDP: -0.9442 log10 NSAF units.

**FDR values and threshold sensitivity**

| State | RAP1A | RAP1B | RAP2A | RAP2B |
| --- | --- | --- | --- | --- |
| GDP | 7.656e-01 | 1.369e-01 | 5.741e-01 | 1.123e-01 |
| GTP | 8.767e-01 | 8.734e-02 | 5.324e-01 | 6.646e-01 |

| State | q = 0.01 | q = 0.05 | q = 0.10 |
| --- | --- | --- | --- |
| GDP | Not selected | Not selected | Not selected |
| GTP | Not selected | Not selected | Not selected |

**Source rows in the original workbook**

- GDP: `{"RAP1A": [14838], "RAP1B": [4215], "RAP2A": [12764], "RAP2B": [3598]}`
- GTP: `{"RAP1A": [15225], "RAP1B": [3012], "RAP2A": [12123], "RAP2B": [14009]}`

**Biological interpretation:** Binds calcium. May be involved in terminal differentiation of keratinocytes

Experimental selection status: RAP2B not selected. Ridge residual: 0.9403.

Review: GTP − GDP = -0.9442. Not specified. Descriptive contrast; no predefined mechanism. Large positive Ridge residuals can reflect high observed signals; primary RAP2B FDR does not support this candidate. Across complete cases, residual–observed Pearson r=0.612, Spearman rho=0.592; a residual is not a specificity statistic.

**Functional literature (UniProt)**

No functional publications retrieved from the UniProt FUNCTION annotation.

**PubMed title/abstract search** — 0 hits; co-mention is not proof of binding.

Query: `("CALML5"[Title/Abstract] OR "CLSP"[Title/Abstract]) AND "RAP2B"[Title/Abstract] NOT 32727735[PMID]`

No publications retrieved by the specified query.

**Curated independent interaction evidence (IntAct/BioGRID)**

No qualifying independent database publication retrieved.

**Integrated validation**

- A549 non-RAP detections: 0/10 (0.0%)
- DepMap expression-adjusted residuals: Not available
- BioPlex non-RAP baits, unfiltered / filtered: 133 / 28
- Independent publications: 0
- HEK293 RAP2B: No records selected
- **Final assessment:** Not supported at primary FDR

AP-MS co-purification, functional annotation and binary interaction evidence
represent different evidence types; none alone establishes RAP2B specificity.
Source: [Kelly et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32727735/).

---

##### Evidence card 2: CALML3

**Protein:** Calmodulin-like protein 3 · **UniProt:** [P27482](https://www.uniprot.org/uniprotkb/P27482/entry) (Exact reviewed human gene match)  
**Selected state:** GDP · **Category:** Largest positive residual

**GDP/GTP comparison (log10 NSAF)**

| State | Observed | Predicted | Residual | Selection status |
| --- | --- | --- | --- | --- |
| GDP | -2.9839 | -3.8304 | 0.8464 | RAP2B not selected |
| GTP | Not available | Not available | Not available | Not assessable |

A complete observed GDP/GTP comparison is unavailable.

**FDR values and threshold sensitivity**

| State | RAP1A | RAP1B | RAP2A | RAP2B |
| --- | --- | --- | --- | --- |
| GDP | 4.876e-01 | 3.362e-01 | 6.614e-01 | 3.922e-01 |
| GTP | Not available | Not available | Not available | Not available |

| State | q = 0.01 | q = 0.05 | q = 0.10 |
| --- | --- | --- | --- |
| GDP | Not selected | Not selected | Not selected |
| GTP | Not assessable | Not assessable | Not assessable |

**Source rows in the original workbook**

- GDP: `{"RAP1A": [11314], "RAP1B": [8582], "RAP2A": [13983], "RAP2B": [9705]}`
- GTP: `{"RAP1A": [], "RAP1B": [], "RAP2A": [], "RAP2B": []}`

**Biological interpretation:** May function as a specific light chain of unconventional myosin-10 (MYO10), also enhances MYO10 translation, possibly by acting as a chaperone for the emerging MYO10 heavy chain protein. May compete with calmodulin by binding, with different affinities, to cellular substrates

Experimental selection status: RAP2B not selected. Ridge residual: 0.8464.

Review: GTP − GDP = unavailable. Not specified. Missing paired signal; cannot assess. Residual ranking is not specificity; the missing GTP observation prevents state comparison. Across complete cases, residual–observed Pearson r=0.612, Spearman rho=0.592; a residual is not a specificity statistic.

**Functional literature (UniProt)**

- [PMID 11278607](https://pubmed.ncbi.nlm.nih.gov/11278607/): The tumor-sensitive calmodulin-like protein is a specific light chain of human unconventional myosin X.
- [PMID 18295593](https://pubmed.ncbi.nlm.nih.gov/18295593/): Calmodulin-like protein enhances myosin-10 translation.

**PubMed title/abstract search** — 0 hits; co-mention is not proof of binding.

Query: `("CALML3"[Title/Abstract]) AND "RAP2B"[Title/Abstract] NOT 32727735[PMID]`

No publications retrieved by the specified query.

**Curated independent interaction evidence (IntAct/BioGRID)**

No qualifying independent database publication retrieved.

**Integrated validation**

- A549 non-RAP detections: 0/3 (0.0%)
- DepMap expression-adjusted residuals: GDP: 0.5796
- BioPlex non-RAP baits, unfiltered / filtered: 209 / 27
- Independent publications: 0
- HEK293 RAP2B: No records selected
- **Final assessment:** Not supported at primary FDR

AP-MS co-purification, functional annotation and binary interaction evidence
represent different evidence types; none alone establishes RAP2B specificity.
Source: [Kelly et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32727735/).

---

##### Evidence card 3: GALC

**Protein:** Galactocerebrosidase · **UniProt:** [P54803](https://www.uniprot.org/uniprotkb/P54803/entry) (Exact reviewed human gene match)  
**Selected state:** GTP · **Category:** Family shared with small absolute residual

**GDP/GTP comparison (log10 NSAF)**

| State | Observed | Predicted | Residual | Selection status |
| --- | --- | --- | --- | --- |
| GDP | -3.4364 | Not available | Not available | Not assessable |
| GTP | -3.0713 | -3.1772 | 0.1059 | Family shared |

Observed GTP − GDP: 0.3650 log10 NSAF units.

**FDR values and threshold sensitivity**

| State | RAP1A | RAP1B | RAP2A | RAP2B |
| --- | --- | --- | --- | --- |
| GDP | Not available | Not available | 3.383e-01 | 2.380e-01 |
| GTP | 9.457e-03 | 4.797e-02 | 4.165e-02 | 1.958e-02 |

| State | q = 0.01 | q = 0.05 | q = 0.10 |
| --- | --- | --- | --- |
| GDP | Not assessable | Not assessable | Not assessable |
| GTP | Not selected | Family shared | Family shared |

**Source rows in the original workbook**

- GDP: `{"RAP1A": [], "RAP1B": [], "RAP2A": [8620], "RAP2B": [6407]}`
- GTP: `{"RAP1A": [844], "RAP1B": [2037], "RAP2A": [1884], "RAP2B": [1233]}`

**Biological interpretation:** Lysosomal hydrolase that removes the terminal galactose from galactosylceramide, a major lipid of the myelin sheath, kidney, and epithelial cells of the small intestine and colon, and from related glycosphingolipids such as galactosylsphingosine (PubMed:8281145, PubMed:8399327). Present at very low abundance/specific activity in tissues relative to other lysosomal enzymes (PubMed:8281145, PubMed:8399327). Requires the lipid-binding activator protein Saposin-A (SapA, a cleavage product of PSAP) to access glycosphingolipid substrates embedded in lysosomal membranes (By similarity)

Experimental selection status: Family shared. Ridge residual: 0.1059.

Review: GTP − GDP = +0.3650. Not specified. Descriptive contrast; no predefined mechanism.  Across complete cases, residual–observed Pearson r=0.612, Spearman rho=0.592; a residual is not a specificity statistic.

**Functional literature (UniProt)**

- [PMID 8281145](https://pubmed.ncbi.nlm.nih.gov/8281145/): Cloning and expression of cDNA encoding human galactocerebrosidase, the enzyme deficient in globoid cell leukodystrophy.
- [PMID 8399327](https://pubmed.ncbi.nlm.nih.gov/8399327/): Galactocerebrosidase from human urine: purification and partial characterization.

**PubMed title/abstract search** — 0 hits; co-mention is not proof of binding.

Query: `("GALC"[Title/Abstract]) AND "RAP2B"[Title/Abstract] NOT 32727735[PMID]`

No publications retrieved by the specified query.

**Curated independent interaction evidence (IntAct/BioGRID)**

No qualifying independent database publication retrieved.

**Integrated validation**

- A549 non-RAP detections: 3/9 (33.3%)
- DepMap expression-adjusted residuals: GDP: 0.1250; GTP: 0.2823
- BioPlex non-RAP baits, unfiltered / filtered: 41 / 18
- Independent publications: 0
- HEK293 RAP2B: No measurement
- **Final assessment:** Family shared in A549

AP-MS co-purification, functional annotation and binary interaction evidence
represent different evidence types; none alone establishes RAP2B specificity.
Source: [Kelly et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32727735/).

---

##### Evidence card 4: DUSP23

**Protein:** Dual specificity protein phosphatase 23 · **UniProt:** [Q9BVJ7](https://www.uniprot.org/uniprotkb/Q9BVJ7/entry) (Exact reviewed human gene match)  
**Selected state:** GDP · **Category:** Family shared with small absolute residual

**GDP/GTP comparison (log10 NSAF)**

| State | Observed | Predicted | Residual | Selection status |
| --- | --- | --- | --- | --- |
| GDP | -2.8619 | -3.1839 | 0.3220 | Family shared |
| GTP | -2.8993 | Not available | Not available | Not assessable |

Observed GTP − GDP: -0.0374 log10 NSAF units.

**FDR values and threshold sensitivity**

| State | RAP1A | RAP1B | RAP2A | RAP2B |
| --- | --- | --- | --- | --- |
| GDP | 8.133e-02 | 5.318e-04 | 3.243e-04 | 1.222e-03 |
| GTP | 1.143e-01 | Not available | 1.078e-03 | 2.952e-04 |

| State | q = 0.01 | q = 0.05 | q = 0.10 |
| --- | --- | --- | --- |
| GDP | Family shared | Family shared | Family shared |
| GTP | Not assessable | Not assessable | Not assessable |

**Source rows in the original workbook**

- GDP: `{"RAP1A": [2869], "RAP1B": [285], "RAP2A": [235], "RAP2B": [387]}`
- GTP: `{"RAP1A": [3654], "RAP1B": [], "RAP2A": [369], "RAP2B": [227]}`

**Biological interpretation:** Protein phosphatase that mediates dephosphorylation of proteins phosphorylated on Tyr and Ser/Thr residues. In vitro, it can dephosphorylate p44-ERK1 (MAPK3) but not p54 SAPK-beta (MAPK10) in vitro. Able to enhance activation of JNK and p38 (MAPK14)

Experimental selection status: Family shared. Ridge residual: 0.3220.

Review: GTP − GDP = -0.0374. Not specified. Descriptive contrast; no predefined mechanism.  Across complete cases, residual–observed Pearson r=0.612, Spearman rho=0.592; a residual is not a specificity statistic.

**Functional literature (UniProt)**

- [PMID 15147733](https://pubmed.ncbi.nlm.nih.gov/15147733/): Molecular cloning and characterization of a novel dual-specificity phosphatase 23 gene from human fetal brain.
- [PMID 15201283](https://pubmed.ncbi.nlm.nih.gov/15201283/): The minimal essential core of a cysteine-based protein-tyrosine phosphatase revealed by a novel 16-kDa VH1-like phosphatase, VHZ.

**PubMed title/abstract search** — 0 hits; co-mention is not proof of binding.

Query: `("DUSP23"[Title/Abstract] OR "LDP3"[Title/Abstract] OR "VHZ"[Title/Abstract]) AND "RAP2B"[Title/Abstract] NOT 32727735[PMID]`

No publications retrieved by the specified query.

**Curated independent interaction evidence (IntAct/BioGRID)**

No qualifying independent database publication retrieved.

**Integrated validation**

- A549 non-RAP detections: 4/6 (66.7%)
- DepMap expression-adjusted residuals: GDP: 0.6992; GTP: 0.4541
- BioPlex non-RAP baits, unfiltered / filtered: 0 / 0
- Independent publications: 0
- HEK293 RAP2B: No measurement
- **Final assessment:** Family shared in A549

AP-MS co-purification, functional annotation and binary interaction evidence
represent different evidence types; none alone establishes RAP2B specificity.
Source: [Kelly et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32727735/).

---

##### Evidence card 5: UBB

**Protein:** Polyubiquitin-B · **UniProt:** [P0CG47](https://www.uniprot.org/uniprotkb/P0CG47/entry) (Exact reviewed human gene match)  
**Selected state:** GTP · **Category:** Incomplete comparator coverage

**GDP/GTP comparison (log10 NSAF)**

| State | Observed | Predicted | Residual | Selection status |
| --- | --- | --- | --- | --- |
| GDP | -1.5312 | Not available | Not available | Not assessable |
| GTP | -1.2277 | Not available | Not available | Not assessable |

Observed GTP − GDP: 0.3035 log10 NSAF units.

**FDR values and threshold sensitivity**

| State | RAP1A | RAP1B | RAP2A | RAP2B |
| --- | --- | --- | --- | --- |
| GDP | 3.594e-02 | Not available | Not available | 3.412e-03 |
| GTP | 4.158e-02 | Not available | Not available | 1.931e-04 |

| State | q = 0.01 | q = 0.05 | q = 0.10 |
| --- | --- | --- | --- |
| GDP | Not assessable | Not assessable | Not assessable |
| GTP | Not assessable | Not assessable | Not assessable |

**Source rows in the original workbook**

- GDP: `{"RAP1A": [1710], "RAP1B": [], "RAP2A": [], "RAP2B": [564]}`
- GTP: `{"RAP1A": [1883], "RAP1B": [], "RAP2A": [], "RAP2B": [205]}`

**Biological interpretation:** Exists either covalently attached to another protein, or free (unanchored). When covalently bound, it is conjugated to target proteins via an isopeptide bond either as a monomer (monoubiquitin), a polymer linked via different Lys residues of the ubiquitin (polyubiquitin chains) or a linear polymer linked via the initiator Met of the ubiquitin (linear polyubiquitin chains). Polyubiquitin chains, when attached to a target protein, have different functions depending on the Lys residue of the ubiquitin that is linked: Lys-6-linked may be involved in DNA repair; Lys-11-linked is involved in ERAD (endoplasmic reticulum-associated degradation) and in cell-cycle regulation; Lys-29-linked is involved in proteotoxic stress response and cell cycle; Lys-33-linked is involved in kinase modification; Lys-48-linked is involved in protein degradation via the proteasome; Lys-63-linked is involved in endocytosis, DNA-damage responses as well as in signaling processes leading to activation of the transcription factor NF-kappa-B. Linear polymer chains formed via attachment by the initiator Met lead to cell signaling. Ubiquitin is usually conjugated to Lys residues of target proteins, however, in rare cases, conjugation to Cys or Ser residues has been observed. When polyubiquitin is free (unanchored-polyubiquitin), it also has distinct roles, such as in activation of protein kinases, and in signaling

Experimental selection status: Not assessable. An OOF prediction is unavailable. Shared ubiquitin sequences may complicate gene-specific protein identification.

Review: GTP − GDP = +0.3035. Not specified. Descriptive contrast; no predefined mechanism. Shared ubiquitin sequences create a potential gene-level identification risk; no Ridge OOF residual is available. Across complete cases, residual–observed Pearson r=0.612, Spearman rho=0.592; a residual is not a specificity statistic.

**Functional literature (UniProt)**

- [PMID 16543144](https://pubmed.ncbi.nlm.nih.gov/16543144/): Differential regulation of EGF receptor internalization and degradation by multiubiquitination within the kinase domain.
- [PMID 19754430](https://pubmed.ncbi.nlm.nih.gov/19754430/): The emerging complexity of protein ubiquitination.
- [PMID 34239127](https://pubmed.ncbi.nlm.nih.gov/34239127/): K29-linked ubiquitin signaling regulates proteotoxic stress response and cell cycle.

**PubMed title/abstract search** — 0 hits; co-mention is not proof of binding.

Query: `("UBB"[Title/Abstract]) AND "RAP2B"[Title/Abstract] NOT 32727735[PMID]`

No publications retrieved by the specified query.

**Curated independent interaction evidence (IntAct/BioGRID)**

No qualifying independent database publication retrieved.

**Integrated validation**

- A549 non-RAP detections: Not assessable
- DepMap expression-adjusted residuals: Not available
- BioPlex non-RAP baits, unfiltered / filtered: 175 / 173
- Independent publications: 0
- HEK293 RAP2B: No measurement
- **Final assessment:** Insufficient evidence for classification

AP-MS co-purification, functional annotation and binary interaction evidence
represent different evidence types; none alone establishes RAP2B specificity.
Source: [Kelly et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32727735/).

---

##### Evidence card 6: RAP1GDS1

**Protein:** Rap1 GTPase-GDP dissociation stimulator 1 · **UniProt:** [P52306](https://www.uniprot.org/uniprotkb/P52306/entry) (Exact reviewed human gene match)  
**Selected state:** GDP · **Category:** Robust family-shared candidate

**GDP/GTP comparison (log10 NSAF)**

| State | Observed | Predicted | Residual | Selection status |
| --- | --- | --- | --- | --- |
| GDP | -1.9162 | -2.3477 | 0.4315 | Family shared |
| GTP | -2.3586 | -2.8143 | 0.4557 | Family shared |

Observed GTP − GDP: -0.4424 log10 NSAF units.

**FDR values and threshold sensitivity**

| State | RAP1A | RAP1B | RAP2A | RAP2B |
| --- | --- | --- | --- | --- |
| GDP | 0.000e+00 | 0.000e+00 | 3.949e-04 | 3.548e-13 |
| GTP | 4.830e-10 | 0.000e+00 | 5.599e-04 | 1.846e-08 |

| State | q = 0.01 | q = 0.05 | q = 0.10 |
| --- | --- | --- | --- |
| GDP | Family shared | Family shared | Family shared |
| GTP | Family shared | Family shared | Family shared |

**Source rows in the original workbook**

- GDP: `{"RAP1A": [5], "RAP1B": [2], "RAP2A": [256], "RAP2B": [10]}`
- GTP: `{"RAP1A": [19], "RAP1B": [4], "RAP2A": [289], "RAP2B": [28]}`

**Biological interpretation:** Acts as a GEF (guanine nucleotide exchange factor) for the Rho family of small GTP-binding proteins (G proteins) that stimulates the dissociation of GDP to enable subsequent binding of GTP (PubMed:11948427, PubMed:1549351, PubMed:20709748, PubMed:28630045, PubMed:30190425). Additionally, appears to chaperone the processing and/or trafficking of small GTPases containing a C-terminal polybasic region independently of GEF activity (PubMed:20709748, PubMed:21242305). Targets include RAP1A/RAP1B, RHOA, RHOB, RHOC, RAC1 and KRAS (PubMed:11948427, PubMed:1549351, PubMed:20709748, PubMed:24415755). Regulates mitochondrial dynamics by controlling RHOT function to promote mitochondrial fission during high calcium conditions (PubMed:27716788). Able to promote the Ca(2+) release from the endoplasmic reticulum via both inositol trisphosphate (Ins3P) and ryanodine sensitive receptors leading to a enhanced mitochondrial Ca(2+) uptake (PubMed:24349085) Acts as a GEF (guanine nucleotide exchange factor) for unprenylated RHOA (PubMed:24415755, PubMed:28630045, PubMed:30190425). Chaperones the entry and passage of small GTPases through the prenylation pathway (PubMed:20709748). Recognizes the last amino acid in the GTPase C-terminal CAAX motif with a preference for 'Leu' over 'Met', indicating involvement in the geranylgeranylation pathway (PubMed:24415755) Acts as a GEF (guanine nucleotide exchange factor) for prenylated RHOA (PubMed:21242305, PubMed:28630045, PubMed:30190425). Acts as a GEF for RHOC (PubMed:21242305). Chaperones the downstream trafficking and/or processing of small newly prenylated GTPases (PubMed:20709748). Escorts RAC1 to the nucleus (PubMed:12551911)

Experimental selection status: Family shared. Ridge residual: 0.4315.

Review: GTP − GDP = -0.4424. GEF hypothesis: approximately zero (no calibrated tolerance). Detected in both states; contrast not demonstrated equivalent. SmgGDS regulates multiple small GTPases, including RAP1A/RAP1B; exchange/chaperone biology supports a family-shared interpretation (PMID 1549351, 11948427; UniProt P52306). It does not establish identical GDP/GTP binding or direct RAP2B exchange. Across complete cases, residual–observed Pearson r=0.612, Spearman rho=0.592; a residual is not a specificity statistic.

**Functional literature (UniProt)**

- [PMID 1549351](https://pubmed.ncbi.nlm.nih.gov/1549351/): Molecular cloning of the human cDNA for a stimulatory GDP/GTP exchange protein for c-Ki-ras p21 and smg p21.
- [PMID 11948427](https://pubmed.ncbi.nlm.nih.gov/11948427/): SmgGDS displays differential binding and exchange activity towards different Ras isoforms.
- [PMID 12551911](https://pubmed.ncbi.nlm.nih.gov/12551911/): Novel mechanism of the co-regulation of nuclear transport of SmgGDS and Rac1.

**PubMed title/abstract search** — 0 hits; co-mention is not proof of binding.

Query: `("RAP1GDS1"[Title/Abstract] OR "SMGGDS"[Title/Abstract]) AND "RAP2B"[Title/Abstract] NOT 32727735[PMID]`

No publications retrieved by the specified query.

**Curated independent interaction evidence (IntAct/BioGRID)**

- [PMID 32296183](https://pubmed.ncbi.nlm.nih.gov/32296183/): A reference map of the human binary protein interactome.

**Integrated validation**

- A549 non-RAP detections: 3/4 (75.0%)
- DepMap expression-adjusted residuals: GDP: 1.6467; GTP: 0.9966
- BioPlex non-RAP baits, unfiltered / filtered: 183 / 39
- Independent publications: 1
- HEK293 RAP2B: All records selected
- **Final assessment:** Robust family-shared association

AP-MS co-purification, functional annotation and binary interaction evidence
represent different evidence types; none alone establishes RAP2B specificity.
Source: [Kelly et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32727735/).

---

##### Evidence card 7: ANXA1

**Protein:** Annexin A1 · **UniProt:** [P04083](https://www.uniprot.org/uniprotkb/P04083/entry) (Exact reviewed human gene match)  
**Selected state:** GTP · **Category:** RAP2B-only candidate at q=0.05

**GDP/GTP comparison (log10 NSAF)**

| State | Observed | Predicted | Residual | Selection status |
| --- | --- | --- | --- | --- |
| GDP | -3.1737 | -3.0289 | -0.1448 | RAP2B not selected |
| GTP | -2.2122 | -2.5749 | 0.3626 | RAP2B-only selected |

Observed GTP − GDP: 0.9615 log10 NSAF units.

**FDR values and threshold sensitivity**

| State | RAP1A | RAP1B | RAP2A | RAP2B |
| --- | --- | --- | --- | --- |
| GDP | 4.673e-01 | 4.036e-01 | 2.317e-01 | 4.538e-01 |
| GTP | 9.534e-02 | 5.189e-02 | 7.257e-02 | 3.205e-02 |

| State | q = 0.01 | q = 0.05 | q = 0.10 |
| --- | --- | --- | --- |
| GDP | Not selected | Not selected | Not selected |
| GTP | Not selected | RAP2B only | Family shared |

**Source rows in the original workbook**

- GDP: `{"RAP1A": [11000], "RAP1B": [9948], "RAP2A": [6279], "RAP2B": [10758]}`
- GTP: `{"RAP1A": [3219], "RAP1B": [2126], "RAP2A": [2622], "RAP2B": [1620]}`

**Biological interpretation:** Plays important roles in the innate immune response as effector of glucocorticoid-mediated responses and regulator of the inflammatory process. Has anti-inflammatory activity (PubMed:8425544). Plays a role in glucocorticoid-mediated down-regulation of the early phase of the inflammatory response (By similarity). Contributes to the adaptive immune response by enhancing signaling cascades that are triggered by T-cell activation, regulates differentiation and proliferation of activated T cells (PubMed:17008549). Promotes the differentiation of T cells into Th1 cells and negatively regulates differentiation into Th2 cells (PubMed:17008549). Has no effect on unstimulated T cells (PubMed:17008549). Negatively regulates hormone exocytosis via activation of the formyl peptide receptors and reorganization of the actin cytoskeleton (PubMed:19625660). Has high affinity for Ca(2+) and can bind up to eight Ca(2+) ions (By similarity). Displays Ca(2+)-dependent binding to phospholipid membranes (PubMed:2532504, PubMed:8557678). Plays a role in the formation of phagocytic cups and phagosomes. Plays a role in phagocytosis by mediating the Ca(2+)-dependent interaction between phagosomes and the actin cytoskeleton (By similarity). In the context of antitumor immunity, interacts with FPR1 on dendritic cells allowing for tumor-associated antigens uptake and cross-presentation to T cells to mount an antitumor specific T cell response Functions at least in part by activating the formyl peptide receptors and downstream signaling cascades (PubMed:15187149, PubMed:22879591, PubMed:25664854). Promotes chemotaxis of granulocytes and monocytes via activation of the formyl peptide receptors (PubMed:15187149). Promotes rearrangement of the actin cytoskeleton, cell polarization and cell migration (PubMed:15187149). Promotes resolution of inflammation and wound healing (PubMed:25664854). Acts via neutrophil N-formyl peptide receptors to enhance the release of CXCL2 (PubMed:22879591)

Experimental selection status: RAP2B-only selected. Ridge residual: 0.3626.

Review: GTP − GDP = +0.9615. Effector hypothesis: positive. Consistent with active-state enrichment, not proof. Annexin A1 is a membrane-associated protein; membrane organization and adhesion are plausible RAP-related themes, not proof of a RAP2B interaction. Positive state contrast is favorable but independent evidence is lacking. Across complete cases, residual–observed Pearson r=0.612, Spearman rho=0.592; a residual is not a specificity statistic.

**Functional literature (UniProt)**

- [PMID 2532504](https://pubmed.ncbi.nlm.nih.gov/2532504/): A dimeric form of lipocortin-1 in human placenta.
- [PMID 2936963](https://pubmed.ncbi.nlm.nih.gov/2936963/): Cloning and expression of human lipocortin, a phospholipase A2 inhibitor with potential anti-inflammatory activity.
- [PMID 8425544](https://pubmed.ncbi.nlm.nih.gov/8425544/): Structural characterization of a biologically active human lipocortin 1 expressed in Escherichia coli.

**PubMed title/abstract search** — 0 hits; co-mention is not proof of binding.

Query: `("ANX1"[Title/Abstract] OR "ANXA1"[Title/Abstract] OR "LPC1"[Title/Abstract]) AND "RAP2B"[Title/Abstract] NOT 32727735[PMID]`

No publications retrieved by the specified query.

**Curated independent interaction evidence (IntAct/BioGRID)**

No qualifying independent database publication retrieved.

**Integrated validation**

- A549 non-RAP detections: 2/10 (20.0%)
- DepMap expression-adjusted residuals: GDP: 0.3828; GTP: 1.1366
- BioPlex non-RAP baits, unfiltered / filtered: 228 / 21
- Independent publications: 0
- HEK293 RAP2B: No records selected
- **Final assessment:** Provisional RAP2B-only candidate, unconfirmed

AP-MS co-purification, functional annotation and binary interaction evidence
represent different evidence types; none alone establishes RAP2B specificity.
Source: [Kelly et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32727735/).

---

##### Evidence card 8: CTNNA1

**Protein:** Catenin alpha-1 · **UniProt:** [P35221](https://www.uniprot.org/uniprotkb/P35221/entry) (Exact reviewed human gene match)  
**Selected state:** GDP · **Category:** RAP2B-only candidate at q=0.05

**GDP/GTP comparison (log10 NSAF)**

| State | Observed | Predicted | Residual | Selection status |
| --- | --- | --- | --- | --- |
| GDP | -2.6957 | -3.1847 | 0.4890 | RAP2B-only selected |
| GTP | -3.1460 | Not available | Not available | Not assessable |

Observed GTP − GDP: -0.4503 log10 NSAF units.

**FDR values and threshold sensitivity**

| State | RAP1A | RAP1B | RAP2A | RAP2B |
| --- | --- | --- | --- | --- |
| GDP | 2.805e-01 | 2.933e-01 | 7.036e-02 | 4.091e-02 |
| GTP | 3.640e-02 | Not available | 5.131e-02 | 1.031e-01 |

| State | q = 0.01 | q = 0.05 | q = 0.10 |
| --- | --- | --- | --- |
| GDP | Not selected | RAP2B only | Family shared |
| GTP | Not assessable | Not assessable | Not assessable |

**Source rows in the original workbook**

- GDP: `{"RAP1A": [7369], "RAP1B": [7645], "RAP2A": [2564], "RAP2B": [1855]}`
- GTP: `{"RAP1A": [1736], "RAP1B": [], "RAP2A": [2115], "RAP2B": [3404]}`

**Biological interpretation:** Associates with the cytoplasmic domain of a variety of cadherins. The association of catenins to cadherins produces a complex which is linked to the actin filament network, and which seems to be of primary importance for cadherins cell-adhesion properties (PubMed:40983751). Can associate with both E- and N-cadherins. Originally believed to be a stable component of E-cadherin/catenin adhesion complexes and to mediate the linkage of cadherins to the actin cytoskeleton at adherens junctions. In contrast, cortical actin was found to be much more dynamic than E-cadherin/catenin complexes and CTNNA1 was shown not to bind to F-actin when assembled in the complex suggesting a different linkage between actin and adherens junctions components. The homodimeric form may regulate actin filament assembly and inhibit actin branching by competing with the Arp2/3 complex for binding to actin filaments. Involved in the regulation of WWTR1/TAZ, YAP1 and TGFB1-dependent SMAD2 and SMAD3 nuclear accumulation (By similarity). May play a crucial role in cell differentiation

Experimental selection status: RAP2B-only selected. Ridge residual: 0.4890.

Review: GTP − GDP = -0.4503. Effector hypothesis: positive. Does not support active-state enrichment. Alpha-catenin participates in adherens junctions, compatible with RAP-related adhesion biology (PMID 11847339). Negative state contrast and frequent background detections weaken an active-effector hypothesis. Across complete cases, residual–observed Pearson r=0.612, Spearman rho=0.592; a residual is not a specificity statistic.

**Functional literature (UniProt)**

- [PMID 25653389](https://pubmed.ncbi.nlm.nih.gov/25653389/): α-Catenin phosphorylation promotes intercellular adhesion through a dual-kinase mechanism.
- [PMID 40983751](https://pubmed.ncbi.nlm.nih.gov/40983751/): UBE2O-mediated ubiquitylation directs cytoplasmic CTNNA1 to promote cell-to-ECM adhesions.

**PubMed title/abstract search** — 0 hits; co-mention is not proof of binding.

Query: `("CTNNA1"[Title/Abstract]) AND "RAP2B"[Title/Abstract] NOT 32727735[PMID]`

No publications retrieved by the specified query.

**Curated independent interaction evidence (IntAct/BioGRID)**

No qualifying independent database publication retrieved.

**Integrated validation**

- A549 non-RAP detections: 3/6 (50.0%)
- DepMap expression-adjusted residuals: GDP: 0.8680; GTP: 0.2101
- BioPlex non-RAP baits, unfiltered / filtered: 3112 / 5
- Independent publications: 0
- HEK293 RAP2B: No measurement
- **Final assessment:** Potential nonspecific detection

AP-MS co-purification, functional annotation and binary interaction evidence
represent different evidence types; none alone establishes RAP2B specificity.
Source: [Kelly et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32727735/).

---
