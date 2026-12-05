"""Cross-reference published prey labels against the pinned human UniProt snapshot."""
from collections import defaultdict
from pathlib import Path
import pandas as pd

root = Path.cwd()
records = pd.read_csv(root / "data/raw/uniprot_human_genes.tsv.gz", sep="\t").fillna("")
primary = defaultdict(set)
synonyms = defaultdict(set)
for accession, name, aliases in records.itertuples(index=False, name=None):
    for symbol in name.split():
        primary[symbol].add(accession)
    for symbol in aliases.split():
        synonyms[symbol].add(accession)

panel = pd.read_csv(root / "data/processed/a549_audited_long.csv", usecols=["Prey"])
model_genes = set(pd.read_csv(root / "data/processed/a549_model_data.csv").gene)
audit = []
for gene in sorted(panel.Prey.dropna().unique()):
    candidates = primary.get(gene, set()) or synonyms.get(gene, set())
    if not candidates:
        status = "Unmapped"
    elif len(candidates) > 1:
        status = "Multiple accessions"
    elif gene in primary:
        status = "Primary symbol"
    else:
        status = "Synonym"
    audit.append((gene, status, "|".join(sorted(candidates)), gene in model_genes))

mapped = pd.DataFrame(audit, columns=["gene", "mapping_status", "accessions", "in_model"])
mapped.to_csv(root / "results/audit/a549_identifier_mapping.csv", index=False)
cards = pd.read_csv(root / "results/biology/a549_evidence_details.csv")
linked = cards.merge(mapped, on="gene", validate="one_to_one")
assert len(linked) == len(cards)
assert linked.accessions.eq(linked.uniprot).all()
print(mapped.groupby(["mapping_status", "in_model"]).size().to_string())
