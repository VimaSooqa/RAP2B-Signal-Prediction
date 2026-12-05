# Clean reproduction on 2026-12-05

Command from the repository root: `python reproduce.py`. Exit code: **0**. The runner created a new directory, `reproduced/run-sdcf3w3b/`, and populated it from the two hash-checked inputs. Each subsequent invocation creates a separate directory and writes its full console transcript to `reproduction_log.txt`.

The run used Python 3.13.17, NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, scikit-learn 1.9.1, Matplotlib 3.11.2, openpyxl 3.1.5 and Tectonic 0.17.0. The installed Python environment also passed `python -m pip check`.

- All **49 reference CSVs** matched, including outer/inner splits, per-fold tuning, selected parameters, baselines, individual predictions, metrics, feature comparisons, family-sharing tables, the identifier audit and card details. Numeric tolerance was rtol=1e-9, atol=1e-10.
- The model configuration and five evidence cards matched the references as text. All five reported UniProt accessions matched the pinned reviewed human reference.
- Independent validation linked all 536 input/target signals to workbook rows, checked 536 held-out predictions for 134 observations from 103 published prey labels, and verified the residual identity, finite inputs, feature allowlist, duplicate exclusion and gene isolation.
- Pooled OOF MAE was 0.458022 for the training mean, 0.289736 for the comparator median, 0.289639 for Ridge and 0.321725 for the forest.
- The command generated the three figures, the four-page A4 report and six-slide PDF. The PDFs delivered in the repository were taken from this run. PDF page counts were checked with pdfinfo and the layouts were rendered for inspection. Matplotlib's noninteractive display messages and the host Fontconfig configuration warning did not prevent file generation.
- Historical diagnostic runs in a different environment gave different fold allocations and numerical results. The submitted analysis uses the retained assignments and pinned environment reproduced above. The written plan remains retrospective.
