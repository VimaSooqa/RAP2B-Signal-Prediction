# LLM Assistance Log

Tools used for this project include ChatGPT and Codex (OpenAI). This retrospective log describes LLM assistance in the RAP2B AP-MS project and subsequent validation stages. My academic background is mathematics, so I used ChatGPT particularly to understand the biological context and interpret the computational results.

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

The initial review of the supplementary methods, PRIDE metadata and Byonic examples left the mapping of spectral counts to purifications, cell contexts and controls unresolved. ChatGPT helped implement the empirical background-tail diagnostic. The subsequent native INT analysis is documented below.

## Review of the revised notebook on 14 December 2026

The supplied working copy already contained the numerical permutation, state-specific median-regression R², cumulative deletion and continuous-background calculations. Codex reviewed the implementations, clarified the two permutation tests and the state decision rule in the notebook, updated the report and documentation and added the new output files to the required set in the reproduction script.

A separate check used the audited data and saved predictions. It reproduced the published q values with SciPy BH adjustment, compared both sets of simulated counts and the candidate indicators for 1,000 draws per state, verified four held-out R² values and 22 paired MAE comparisons without refitting, and checked all 16 candidate–state categories. Three changed labels were already unsupported at the primary FDR cutoff. This retrospective rule does not supply independent evidence of an interaction.

Codex then checked PRIDE PXD015485, the supplementary methods and the published A549 table and ran the official SAINTexpress-int 3.6 Windows program locally. The exploratory design used linear NSAF and 116 per-gene background entries as proxies. Separate GDP and GTP runs were repeated with shuffled background order and with exclusions applied before fitting. Codex added the checks to f.17 and revised the existing report, README and methods. Every GTP observation passed, making threshold-based prioritization uninformative. The single summarized target per state and the unverified control mapping limit interpretation. No raw spectral counts were invented and no SAINTexpress-spc result is claimed.

## Responsibility

I take responsibility for the submitted computational analysis, verification of outputs and conclusions. LLM-assisted code and writing are disclosed above. The biological conclusions remain limited by available measurements, identifier mapping, experimental design and independent evidence.
