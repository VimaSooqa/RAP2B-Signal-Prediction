# LLM Assistance Log

Tool: ChatGPT (OpenAI). This retrospective log describes the use of LLM assistance in the RAP2B AP-MS project and its revision following supervisor feedback. My academic background is mathematics rather than biology, so I used ChatGPT particularly to understand the biological context and interpret the computational results.

## Author contribution

My contribution focused on the computational and statistical investigation, the integration of the analysis into a single executable notebook, and verification of the results. I worked through the data audit, prediction task, model evaluation and sensitivity analysis, obtained the input datasets, executed the analysis in my local Python environment and inspected the resulting tables, metrics and plots. I also reviewed the project against the supervisor's comments, organized the repository structure, generated the input manifest and performed the clean-directory reproduction check.

## LLM assistance

The main emphasis of the assistance was biological interpretation: understanding AP-MS measurements, RAP-family associations, nucleotide states, FDR-based selection and the distinction between co-purification and direct binding. ChatGPT helped interpret the evidence for individual candidate proteins and formulate cautious conclusions using UniProt, PubMed, DepMap, BioPlex, IntAct, BioGRID and the HEK293 comparison. Biological claims are based on the referenced publications and database records, not on the LLM itself.

Additional assistance included drafting and reviewing Python code for preprocessing, model evaluation and supplementary analyses, troubleshooting, refactoring the notebook, and preparing reproducibility scripts and documentation. These contributions were integrated into the project and tested locally rather than treated as independently verified outputs.

## Verification of numerical results

During the first clean-directory run, the Random Forest MAE for outer fold 4 differed between the reference and reproduced results (approximately 0.3261 versus 0.3277). The primary Ridge MAE was 0.2896 and the comparator-median baseline MAE was 0.2897 in the reproduced run.

I changed `rf_n_jobs` from `-1` to `1`, retained the fixed random seed, regenerated the reference results and executed `python reproduce.py` again on 2026-12-05. The terminal reported `PASS`. The successful run demonstrates agreement within the script's comparison criteria in the local environment; it does not prove that parallel execution was the sole cause of the earlier discrepancy or guarantee identical outputs on every platform.

## Extended statistical and biological validation

The analysis was extended to include additional
robustness checks and biological validation.

LLM assistance included the implementation and review of:

- Paired gene-level bootstrap confidence intervals.
- Repeated nested cross-validation.
- Family-grouped validation.
- Signal correlation and residual diagnostics.
- Nucleotide-state contrasts.
- Protein identification sensitivity.
- Integrated biological evidence visualization.
- Exploratory candidate screening.

The original modelling procedure, hyperparameter
configuration and primary validation design were retained.

All additional analyses were executed locally, and their
results were inspected before updating the interpretation.

## Responsibility

I take responsibility for the computational analysis presented in this repository and the conclusions drawn from its results. LLM-assisted code and writing are disclosed above. The biological conclusions remain limited by the available experimental measurements and independent evidence, as documented in the notebook.
