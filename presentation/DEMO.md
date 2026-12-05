# Ten-minute demonstration

Open RAP2B-demo.pdf, the A549 sheet of the original workbook, the CALML5 evidence card and a terminal at the project root. Use presentation mode. The times below include the live checks.

| Time | Slide and action | What to explain |
|---|---|---|
| 0:00–1:00 | 1 · Introduce the experiment | Purifying a bait can recover an entire complex. For a given prey and nucleotide state, the target is its recorded signal in the RAP2B purification. The published scale is already log10 NSAF. |
| 1:00–2:30 | 2 · Show the coverage counts | Start from 767 GDP targets and 728 GTP targets. Requiring signals for all four baits leaves 98 and 36. Describe the Luciferase exclusions and explain why a missing comparator cannot be interpreted as a negative. |
| 2:30–4:20 | 3 · Open the outer-fold summary and model comparison | Point to zero shared genes in each fold. Explain which partitions fit the scaler, select parameters and supply the final predictions. The training-mean baseline has undefined rank correlation within each fold. Compare it with the row median and Ridge. |
| 4:20–5:40 | 4 · Follow the feature curve from left to right | All three fits see the same 134 observations. RAP1B makes virtually no overall difference. The change after adding RAP1A varies across folds. Use the paired differences table to show the one fold in which error increased. |
| 5:40–8:10 | 5 · Trace a prediction live | Filter the OOF table to CALML5, GDP, Ridge. Open Excel row 3598 on A549 and read Bait, Prey, Qualifier, NSAF and FDR. Subtract the held-out prediction from the observed value. Compare with CALML5 in GTP and its much smaller residual. Run `python verify_outputs.py` and explain how the same source-row check extends to all 536 signals. |
| 8:10–10:00 | 6 · Compare GALC with UBB and close | Open their cards. GALC has all four GTP FDR values. UBB lacks two comparators despite passing the RAP2B cutoff. Compare family sharing across thresholds. Finish with complete-case bias, shared study conditions and the limits of co-purification evidence. |

The full rebuild command is `python reproduce.py`. The numerical check can run live independently of PDF compilation.
