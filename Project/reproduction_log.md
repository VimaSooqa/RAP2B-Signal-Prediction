# Reproduction log — diagnostic run, not final reproduction

A clean directory was created using the uploaded `rap2b_analysis(2).ipynb` and uploaded workbook (SHA-256 recorded in the manifest). All 39 code cells were executed in order in a fresh Python process, with a noninteractive Matplotlib backend. The diagnostic runtime was 25.55 s; 45 files in `results/` and four in `data/processed/` were generated. This was a code-cell execution rather than a full nbconvert notebook run. The notebook's embedded original Python metadata reports 3.13.17; its exact package versions were not present in the supplied notebook. The diagnostic configuration JSON records Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0, Matplotlib 3.10.8 and openpyxl 3.1.5.

## Comparison (original notebook saved output vs diagnostic run)

| Model | Original OOF MAE | Diagnostic OOF MAE |
|---|---:|---:|
| Training Mean | 0.4580 | 0.459808 |
| Comparator Median | 0.2897 | 0.289736 |
| Ridge | 0.2896 | 0.278894 |
| Random Forest | 0.3217 | 0.305445 |

Both runs contain 134 modelling observations from 103 unique genes (GDP 98, GTP 36). The diagnostic run passed all notebook assertions and the separate structural and provenance checks (536 source signals and 536 OOF predictions). The candidate annotation check failed: RAP1GDS1 replaced DUSP23 and lacked the hard-coded biological annotation. The original Random Forest prose is stale: the stored overall MAE is 0.3217 rather than 0.3220; state MAEs are 0.3112 and 0.3503 rather than 0.3115 and 0.3507.

The training-mean and fold-level results differ, consistent with different gene fold allocations; exact original assignment files are required to establish the cause. The diagnostic environment cannot be claimed to reproduce the original results. No tuning or selection of alternative folds to improve outer results was performed. Retain the original assignments and configuration, capture the original software environment, and run `python reproduce.py` there; update this log with the outcome. The final report must use a single verified run, not a mixture of runs.
