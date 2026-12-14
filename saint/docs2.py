from pathlib import Path
import os,json
os.chdir('../project')
exec(Path('../docs.py').read_text(encoding='utf8').split("edit('README.md',")[0])
edit('README.md',{
'**Alternative scoring.**':"""### SAINTexpress-int sensitivity analysis (f.17)

We ran the [Windows SAINTexpress-int 3.6 executable](https://sourceforge.net/projects/saint-apms/files/) separately for GDP and GTP. The published per-gene log10 NSAF signals and 116 background values were converted to linear NSAF. **This is a nonstandard use of the intensity model.** NSAF is derived from spectral counts. The source provides neither measured MS1 intensities nor verified matched control and replicate identities for this analysis. The background positions represent each gene’s reference distribution. We did not use instrument blanks as controls, duplicate the single Luciferase experiment or infer raw counts.

| State | Full fit, BFDR ≤ 0.05 | Retained rows | Kelly q ≤ 0.05 | SAINT BFDR ≤ 0.05 on retained rows | Both | Refit on retained rows only |
|---|---:|---:|---:|---:|---:|---:|
| GDP | 4/799 | 767 | 43 | 3 | 3 | 2 |
| GTP | 755/755 | 728 | 217 | 728 | 217 | 728 |

In GDP, RAP1GDS1, TNNI1 and RHOA passed after audit. Refitting on retained rows moved RHOA above the cutoff (0.049 to 0.094). CTNNA1 GDP had BFDR 0.464. In GTP **every row passed**, including ANXA1. This cutoff cannot prioritize GTP candidates. Reordering background values independently within genes left the printed scores and BFDR unchanged. This check does not validate the controls. BFDR is reported to three decimal places by the program.

The original Kelly FDR remains primary. A spectral-count SAINTexpress-spc analysis remains unresolved because [PRIDE PXD015485](https://www.ebi.ac.uk/pride/archive/projects/PXD015485) does not establish a verified mapping of purifications, gel fractions and matched negative controls for this comparison. The empirical tail check above uses separate BH-adjusted probabilities and produced no selections in either state.

[State summary](results/biology/a549_saint_int_summary.csv) · [Audited comparisons](results/biology/a549_saint_int_comparison.csv) · [Eight candidates](results/biology/a549_saint_int_candidates.csv) · [Native outputs and input hashes](data/saint_int_3_6.zip)""",
'The manifest covers six':"""The manifest covers six original data files, 28 cached API responses including three g:Profiler snapshots, and one archive of native SAINTexpress-int outputs. The script checks file sizes and SHA-256 hashes, stages inputs in a fresh directory, blocks uncached GET and POST requests and runs the notebook. It checks the output file set and required files, compares CSVs numerically (\x60rtol=1e-9\x60, \x60atol=1e-15\x60) and compares JSON and Markdown content. It verifies API cache usage separately.

**Replay modes for f.17.** By default the notebook rebuilds and checks the 18 SAINT input files against their SHA-256 hashes and reads six saved native result tables. To rerun all six fits, extract [SAINTexpress_v3.6_Win64_binaries.zip](https://sourceforge.net/projects/saint-apms/files/SAINTexpress_v3.6_Win64_binaries.zip/download) on Windows. Set the following variable in the shell that launches the notebook or reproduction script. Adjust the executable path to match the installation.

\x60\x60\x60powershell
$env:SAINTEXPRESS_INT = (Resolve-Path .\\SAINTexpress-int.exe).Path
python reproduce.py
\x60\x60\x60

The notebook checks executable SHA-256 \x6014f95d552651a7348ca7eddafd9490b6b4eeabb64156b3aa99d702cee32ebaf9\x60, runs \x60SAINTexpress-int.exe -L116 -R1 inter.txt prey.txt bait.txt\x60 in separate temporary directories and compares each complete parsed list.txt table with its archived counterpart. No executable is bundled.""",
})
edit('analysis_plan.md',{
'- **f.17 ':'''- **f.17a — Empirical background tails.** For each audited target, let m be the number of finite background values and k the count at least as large as the observed log10 NSAF. Calculate p = (k + 1)/(m + 1), including ties, and apply BH separately in GDP and GTP. Compare q ≤ 0.05 with the published FDR among jointly assessable observations. Export comparison, summary and candidate tables under \x60a549_empirical_background_*\x60. The minimum p is 1/117 for 116 background entries. Exchangeability is unverified.
- **f.17b — Exploratory SAINTexpress-int 3.6.** Work separately within each state. Fit all RAP2B observations in A549 Supplementary Table 2 before applying exclusions, then compare the reported BFDR ≤ 0.05 with Kelly q ≤ 0.05 on the same audited rows. The fit includes one summarized test per state. Convert both test and background log10 NSAF values to positive linear proxies using 10 raised to the reported value. Represent each prey by its gene symbol, using 0 for the unused length field in INT mode. Populate 116 reference slots in the order supplied for each gene. Run the native Windows engine with \x60-L116 -R1\x60 and no network prior. Read the printed AvgP, SaintScore and BFDR. A displayed 0.000 reflects output precision. Retain all eight candidates by state, with missing measurements left blank.
- **f.17b — Sensitivity and scope.** In each state repeat the run after independently permuting background positions within each gene (NumPy seed 2027). Compare all printed scores and BFDR by gene. Also refit using only retained records to test dependence on exclusion timing. These checks are retrospective. Flag states with no discrimination at the cutoff. Archive the six native outputs, logs and 18 input digests in \x60data/saint_int_3_6.zip\x60. Save \x60a549_saint_int_comparison.csv\x60, \x60a549_saint_int_summary.csv\x60 and \x60a549_saint_int_candidates.csv\x60. Section f.17 can replay the archive or execute the verified binary and check all six outputs.
- **Limitations of f.17.** Both diagnostics reuse Kelly backgrounds. The NSAF proxy differs from measured MS1 intensities, and the 116 positions do not establish matched replicate identities. A single Renilla Luciferase control cannot estimate between-control variance. The [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD015485) describes gel fractionation and multiple cell contexts. The mapping of spectral counts to A549 purifications and suitable controls remains unresolved. Do not treat gel slices as biological replicates or technical blanks as biological controls. SAINTexpress-spc was not run. The primary Kelly FDR and integrated evidence categories are unchanged.''',
})
edit('assistance_log.md',{
'A SAINTexpress comparison':'The initial review of the supplementary methods, PRIDE metadata and Byonic examples left the mapping of spectral counts to purifications, cell contexts and controls unresolved. ChatGPT helped implement the empirical background-tail diagnostic. The subsequent native INT analysis is documented below.',
'The full notebook was also replayed':'Codex then checked PRIDE PXD015485, the supplementary methods and the published A549 table and ran the official SAINTexpress-int 3.6 Windows program locally. The exploratory design used linear NSAF and 116 per-gene background entries as proxies. Separate GDP and GTP runs were repeated with shuffled background order and with exclusions applied before fitting. Codex added the checks to f.17 and revised the existing report, README and methods. Every GTP observation passed, making threshold-based prioritization uninformative. The single summarized target per state and the unverified control mapping limit interpretation. No raw spectral counts were invented and no SAINTexpress-spc result is claimed.',
})
