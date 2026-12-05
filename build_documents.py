"""Typeset the report and demonstration from the tables of one analysis run."""
from pathlib import Path
import shutil
import subprocess
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parent
output = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT
results = output / "results"
report = output / "report"
report.mkdir(exist_ok=True)
metrics = pd.read_csv(results / "metrics/a549_model_comparison.csv")
states = pd.read_csv(results / "metrics/a549_state_comparison.csv").pivot(
    index="Model", columns="State", values="OOF_MAE")
features = pd.read_csv(results / "feature_analysis/a549_feature_comparison.csv")
sharing = pd.read_csv(results / "biology/a549_family_sharing_summary.csv")
cards = pd.read_csv(results / "biology/a549_evidence_details.csv")


def number(value):
    return "---" if pd.isna(value) else f"{value:.4f}"


def rows(name, records):
    lines = [" & ".join(map(str, record)) + r" \\" for record in records]
    return "\\newcommand{\\" + name + "}{%\n" + "\n".join(lines) + "\n}\n"


tables = rows("modelrows", (
    [r.Model, number(r.OOF_MAE), number(r.OOF_Spearman), number(states.at[r.Model, "GDP"]),
     number(states.at[r.Model, "GTP"])] for r in metrics.itertuples()))
tables += rows("featurerows", (
    [r["Features"].replace("x_", "").replace(", state_indicator", ""), number(r["OOF_MAE"])]
    for _, r in features.iterrows()))
tables += rows("sharingrows", (
    [r["State"], f"{r['FDR cutoff']:.2f}", r["U_sel"], r["RAP2B selected"],
     r["Family shared"], r["RAP2B only"]] for _, r in sharing.iterrows()))
tables += rows("cardrows", (
    [r.gene, r.state, number(r.observed), number(r.prediction), number(r.residual)]
    for r in cards.itertuples()))
(report / "tables.tex").write_text(tables, encoding="utf-8")
for folder, filename in [("report", "RAP2B-report.pdf"), ("presentation", "RAP2B-demo.pdf")]:
    target = output / folder
    target.mkdir(exist_ok=True)
    source = ROOT / folder / "main.tex"
    if output != ROOT:
        shutil.copy2(source, target)
    subprocess.run(["tectonic", "main.tex"], cwd=target, check=True)
    (target / "main.pdf").replace(target / filename)
