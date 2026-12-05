### Evidence Card 1: CALML5

- **UniProt:** [Q9NZT1](https://www.uniprot.org/uniprotkb/Q9NZT1/entry)
- **Protein:** Calmodulin-like protein 5
- **Selected state:** GDP
- **Candidate category:** Largest positive residual

#### GDP/GTP comparison

| State | Observed | Predicted | Residual | Selection status |
|---|---|---|---|---|
| GDP | -1.3179 | -2.2582 | 0.9403 | RAP2B not selected |
| GTP | -2.2620 | -2.2849 | 0.0228 | RAP2B not selected |

#### FDR values

| State | RAP1A | RAP1B | RAP2A | RAP2B |
|---|---|---|---|---|
| GDP | 0.7656 | 0.1369 | 0.5741 | 0.1123 |
| GTP | 0.8767 | 0.0873 | 0.5324 | 0.6646 |

#### Source rows

- GDP: `{"RAP1A": [14838], "RAP1B": [4215], "RAP2A": [12764], "RAP2B": [3598]}`

- GTP: `{"RAP1A": [15225], "RAP1B": [3012], "RAP2A": [12123], "RAP2B": [14009]}`

Observed GTP − GDP: -0.9442 log10 NSAF units (descriptive contrast).

#### Biological interpretation

CALML5 participates in epidermal differentiation and binds stratifin. Ridge underpredicts the recorded RAP2B signal, but RAP2B does not pass the primary FDR cutoff.

**Independent RAP2B interaction evidence:**
Not identified in the limited literature search.

**Functional literature:**
[PubMed 26545810](https://pubmed.ncbi.nlm.nih.gov/26545810/).

**Original AP-MS data:**
[Kelly et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/).

---

### Evidence Card 2: CALML3

- **UniProt:** [P27482](https://www.uniprot.org/uniprotkb/P27482/entry)
- **Protein:** Calmodulin-like protein 3
- **Selected state:** GDP
- **Candidate category:** Largest positive residual

#### GDP/GTP comparison

| State | Observed | Predicted | Residual | Selection status |
|---|---|---|---|---|
| GDP | -2.9839 | -3.8304 | 0.8464 | RAP2B not selected |
| GTP | Not available | Not available | Not available | Not assessable |

#### FDR values

| State | RAP1A | RAP1B | RAP2A | RAP2B |
|---|---|---|---|---|
| GDP | 0.4876 | 0.3362 | 0.6614 | 0.3922 |
| GTP | Not available | Not available | Not available | Not available |

#### Source rows

- GDP: `{"RAP1A": [11314], "RAP1B": [8582], "RAP2A": [13983], "RAP2B": [9705]}`

- GTP: `{"RAP1A": [], "RAP1B": [], "RAP2A": [], "RAP2B": []}`

A complete observed GDP/GTP comparison is unavailable.

#### Biological interpretation

CALML3 regulates myosin-10 and cell motility. Despite the large positive residual, RAP2B does not pass the primary FDR cutoff.

**Independent RAP2B interaction evidence:**
Not identified in the limited literature search.

**Functional literature:**
[PubMed 17130134](https://pubmed.ncbi.nlm.nih.gov/17130134/).

**Original AP-MS data:**
[Kelly et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/).

---

### Evidence Card 3: GALC

- **UniProt:** [P54803](https://www.uniprot.org/uniprotkb/P54803/entry)
- **Protein:** Galactocerebrosidase
- **Selected state:** GTP
- **Candidate category:** Family shared with small absolute residual

#### GDP/GTP comparison

| State | Observed | Predicted | Residual | Selection status |
|---|---|---|---|---|
| GDP | -3.4364 | Not available | Not available | Not assessable |
| GTP | -3.0713 | -3.1772 | 0.1059 | Family shared |

#### FDR values

| State | RAP1A | RAP1B | RAP2A | RAP2B |
|---|---|---|---|---|
| GDP | Not available | Not available | 0.3383 | 0.2380 |
| GTP | 0.0095 | 0.0480 | 0.0416 | 0.0196 |

#### Source rows

- GDP: `{"RAP1A": [], "RAP1B": [], "RAP2A": [8620], "RAP2B": [6407]}`

- GTP: `{"RAP1A": [844], "RAP1B": [2037], "RAP2A": [1884], "RAP2B": [1233]}`

Observed GTP − GDP: 0.3650 log10 NSAF units (descriptive contrast).

#### Biological interpretation

GALC is a lysosomal enzyme involved in galactolipid metabolism. Its family-shared selection and small residual indicate agreement with comparator-based predictions.

**Independent RAP2B interaction evidence:**
Not identified in the limited literature search.

**Functional literature:**
[PubMed 8281145](https://pubmed.ncbi.nlm.nih.gov/8281145/).

**Original AP-MS data:**
[Kelly et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/).

---

### Evidence Card 4: DUSP23

- **UniProt:** [Q9BVJ7](https://www.uniprot.org/uniprotkb/Q9BVJ7/entry)
- **Protein:** Dual specificity protein phosphatase 23
- **Selected state:** GDP
- **Candidate category:** Family shared with small absolute residual

#### GDP/GTP comparison

| State | Observed | Predicted | Residual | Selection status |
|---|---|---|---|---|
| GDP | -2.8619 | -3.1839 | 0.3220 | Family shared |
| GTP | -2.8993 | Not available | Not available | Not assessable |

#### FDR values

| State | RAP1A | RAP1B | RAP2A | RAP2B |
|---|---|---|---|---|
| GDP | 0.0813 | 0.0005 | 0.0003 | 0.0012 |
| GTP | 0.1143 | Not available | 0.0011 | 0.0003 |

#### Source rows

- GDP: `{"RAP1A": [2869], "RAP1B": [285], "RAP2A": [235], "RAP2B": [387]}`

- GTP: `{"RAP1A": [3654], "RAP1B": [], "RAP2A": [369], "RAP2B": [227]}`

Observed GTP − GDP: -0.0374 log10 NSAF units (descriptive contrast).

#### Biological interpretation

DUSP23 regulates beta-catenin phosphorylation and cell adhesion. Its family-shared selection does not support RAP2B-only selection within the tested panel.

**Independent RAP2B interaction evidence:**
Not identified in the limited literature search.

**Functional literature:**
[PubMed 27255161](https://pubmed.ncbi.nlm.nih.gov/27255161/).

**Original AP-MS data:**
[Kelly et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/).

---

### Evidence Card 5: UBB

- **UniProt:** [P0CG47](https://www.uniprot.org/uniprotkb/P0CG47/entry)
- **Protein:** Polyubiquitin-B
- **Selected state:** GTP
- **Candidate category:** Incomplete comparator coverage

#### GDP/GTP comparison

| State | Observed | Predicted | Residual | Selection status |
|---|---|---|---|---|
| GDP | -1.5312 | Not available | Not available | Not assessable |
| GTP | -1.2277 | Not available | Not available | Not assessable |

#### FDR values

| State | RAP1A | RAP1B | RAP2A | RAP2B |
|---|---|---|---|---|
| GDP | 0.0359 | Not available | Not available | 0.0034 |
| GTP | 0.0416 | Not available | Not available | 0.0002 |

#### Source rows

- GDP: `{"RAP1A": [1710], "RAP1B": [], "RAP2A": [], "RAP2B": [564]}`

- GTP: `{"RAP1A": [1883], "RAP1B": [], "RAP2A": [], "RAP2B": [205]}`

Observed GTP − GDP: 0.3035 log10 NSAF units (descriptive contrast).

#### Biological interpretation

UBB contributes to cellular ubiquitin pools. Incomplete RAP1B and RAP2A coverage prevents prediction and formal family-sharing assessment. Shared ubiquitin sequences complicate gene-specific interpretation.

**Independent RAP2B interaction evidence:**
Not identified in the limited literature search.

**Functional literature:**
[PubMed 29130934](https://pubmed.ncbi.nlm.nih.gov/29130934/).

**Original AP-MS data:**
[Kelly et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710624/).

---
