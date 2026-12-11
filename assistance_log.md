# LLM Assistance Log

Tool: ChatGPT (OpenAI). This retrospective log describes the use of LLM assistance in the RAP2B AP-MS project and subsequent validation stages. My academic background is mathematics rather than biology, so I used ChatGPT particularly to understand the biological context and interpret the computational results.

## Author contribution

My contribution focused on the computational and statistical investigation, integration into a single executable notebook, and verification of results. I obtained input datasets, executed the analysis in my local Python environment, inspected the resulting metrics, tables and plots, organized the repository, and performed the clean-directory reproduction check of the first validation stage. I supplied the supplementary methods, PRIDE file list, experimental-design metadata and example Byonic results for the SAINT feasibility investigation.

## LLM assistance

ChatGPT helped explain AP-MS, RAP-family associations, nucleotide states, FDR-based selection and the distinction between co-purification and direct binding. It assisted with the interpretation of UniProt, PubMed, DepMap, BioPlex, IntAct, BioGRID and HEK293 evidence. Additional assistance included drafting and reviewing Python code, preprocessing, model evaluation, troubleshooting, notebook organization, reproduction scripts, report and presentation preparation. Biological claims are grounded in the referenced publications and database records rather than in the LLM itself.

## Verification of numerical results

During the first clean-directory run, the Random Forest MAE for outer fold 4 differed between the reference and reproduced results (approximately 0.3261 versus 0.3277). The primary Ridge MAE was 0.2896 and the comparator-median MAE was 0.2897 in the reproduced run. I changed `rf_n_jobs` from `-1` to `1`, retained the fixed seed, regenerated reference outputs and executed `python reproduce.py` again on 2026-12-05; the terminal reported PASS. This does not prove that parallel execution was the sole cause or guarantee agreement on every platform.

## First post-hoc validation stage

LLM assistance included implementation and review of paired gene-level bootstrap confidence intervals, repeated nested grouped CV, family-grouped validation, signal correlations, residual diagnostics, nucleotide-state contrasts, protein identification sensitivity, integrated evidence visualization and exploratory candidate screening. The original modelling procedure, hyperparameter configuration and primary validation design were retained. Additional analyses were executed locally and their outputs inspected. The first expanded pipeline passed the clean-directory check on 2026-12-07 with 31 manifest entries.

## Second post-hoc validation stage

ChatGPT assisted with implementation, simplification and review of section f of the notebook: database-partner coverage, conditional permutations, family-sharing intervals, background-threshold sensitivity, non-panel selections, median regression, held-out R², single-comparator models, conditional sample-size simulation, extreme-error deletion checks, bait/state coverage, scale calibration, excluded strong signals, full paired state contrasts, continuous background diagnostics, HEK293 modelling and selection overlap, empirical background-tail sensitivity and g:Profiler enrichment. It also helped update the methodology record, README and research report from the saved outputs.

The numerical results were obtained by executing the notebook locally and saving its outputs; subsequent review compared the displayed results and implementation with the original analysis and requested checks. The median-regression and Ridge comparisons preserve existing held-out folds and verify observation keys, fold assignments and targets. The full paired-target contrast was distinguished from the complete-case contrast; the two populations give different directions. The original source tables and primary model design were retained. The g:Profiler outputs were obtained in the local environment, with requests, responses and retrieval metadata cached and registered in the input manifest. Verification of the expanded pipeline is recorded separately in `results/reproduction_log.txt`; saved notebook outputs alone do not demonstrate independent reproduction.

A SAINTexpress comparison was investigated but not completed: the available supplementary methods, PRIDE metadata and example Byonic tables did not establish the necessary purification, cell-context and control mapping. ChatGPT helped implement an exploratory empirical background-tail diagnostic instead. It is not a SAINT result or independent confirmation and does not replace the primary published FDR. Its finite background size and unverified exchangeability limit interpretation. Continuous-background diagnostics also do not constitute a complete recalculation of integrated biological verdicts.

## Responsibility

I take responsibility for the submitted computational analysis, verification of outputs and conclusions. LLM-assisted code and writing are disclosed above. The biological conclusions remain limited by available measurements, identifier mapping, experimental design and independent evidence. The second-stage reproduction status must be determined from the actual clean-directory execution log.
