import os,hashlib,json,zipfile,shutil
import pandas as pd, numpy as np
from pathlib import Path
src=Path.cwd()
os.chdir('../project')
p=Path('data/saint_int_3_6.zip')
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
    for run in sorted((src/'trial').glob('*/*')):
        sub=run.relative_to(src/'trial').as_posix()+'/'
        for f in ('inter.txt','prey.txt','bait.txt'):
            z.writestr(sub+f+'.sha256',hashlib.sha256((run/f).read_bytes()).hexdigest())
        z.write(run/'list.txt',sub+'list.txt')
        z.write(run/'engine.log',sub+'engine.log')
m=Path('input_manifest.csv')
line=f'{p.as_posix()},saint_output,https://sourceforge.net/projects/saint-apms/files/SAINTexpress_v3.6_Win64_binaries.zip/download,2026-12-14,{p.stat().st_size},{hashlib.sha256(p.read_bytes()).hexdigest()}'
m.write_bytes(('\n'.join(l for l in m.read_text().splitlines() if not l.startswith(p.as_posix()))+'\n'+line+'\n').encode())
panel=pd.read_csv('data/processed/a549_audited_long.csv')
biology_dir=Path('results/biology')
stage2_candidates=pd.read_csv(biology_dir/'a549_final_biological_assessment.csv').gene.tolist()
states=['GDP','GTP']
stage2_q=.05
stage2_target='RAP2B'
stage2_seed=2027
stage2_keys=['gene','state']
outs=[]
def display(t):
    print(t.to_string(index=False))
    outs.append(dict(output_type='display_data',metadata={},data={'text/plain':t.to_string().splitlines(True),'text/html':t._repr_html_().splitlines(True)}))
code=(src/'native.py').read_text(encoding='utf-8')
exec(code)

nbp=Path('rap2b_analysis.ipynb')
if not (src/'before.ipynb').exists():shutil.copy2(nbp,src/'before.ipynb')
nb=json.loads((src/'before.ipynb').read_text(encoding='utf8'))
cells=nb['cells']
cells[172]['source']="""### f.17. Empirical background tails and exploratory SAINTexpress-int

The first calculation uses empirical tail probabilities and state-wise BH adjustment. The second runs the [SAINTexpress-int 3.6 Windows program](https://sourceforge.net/projects/saint-apms/files/). Both reuse Kelly’s background data.

**Nonstandard input.** Convert the target and its 116 background values from log10 NSAF to linear NSAF. These continuous proxies derive from spectral counts and differ from measured MS1 intensities. Use a single summarized RAP2B test per state. Background positions represent the published per-gene reference distributions. Their identities as matched control purifications cannot be verified. No technical blanks, artificial replicates or reconstructed spectral counts are used. SAINTexpress-spc remains untested.

**Checks.** Fit separately on all GDP and GTP records before applying the study exclusions. Compare reported BFDR ≤ 0.05 with Kelly q ≤ 0.05 on the retained rows. Refit after exclusions and independently shuffle each gene’s background order to test sensitivity to column alignment. BFDR is rounded by the executable. Zero denotes a printed value. If all rows pass, thresholding gives no discrimination in that state.

Setting `SAINTEXPRESS_INT` to the verified executable reruns all six fits. Offline runs regenerate and check the three input files for each fit, then read the archived native outputs. The published FDR remains primary.""".splitlines(True)
cells[173]['source']=(''.join(cells[173]['source']).rstrip()+'\n\n'+code).splitlines(True)
cells[173]['outputs'].extend(outs)
a='SAINTexpress could not be completed because purification and suitable control assignments were not verified.'
b='SAINTexpress-int 3.6 used linear NSAF as a proxy for intensity and 116 background entries per gene. At reported BFDR ≤ 0.05, {int(saint_summary.iloc[0].SAINT_pass)}/{int(saint_summary.iloc[0].audited_n)} audited GDP and {int(saint_summary.iloc[1].SAINT_pass)}/{int(saint_summary.iloc[1].audited_n)} audited GTP rows passed. All GTP rows passed, so this threshold cannot prioritize ANXA1. CTNNA1 GDP did not pass. These exploratory scores lack verified matched controls and replicate-level measurements. SAINTexpress-spc was not run.'
fixed=b.split('At reported')[0]+'At reported BFDR ≤ 0.05, 3/767 audited GDP and 728/728 audited GTP rows passed. All GTP rows passed,'+b.split('All GTP rows passed,')[1]
cells[177]['source']=[l.replace(a,b) for l in cells[177]['source']]
data=cells[177]['outputs'][0]['data']
data['text/markdown']=[l.replace(a,fixed) for l in data['text/markdown']]
nbp.write_bytes((json.dumps(nb,ensure_ascii=False,indent=1)+'\n').encode())
p=biology_dir/'a549_final_conclusions.md'
p.write_text(p.read_text(encoding='utf8').replace(a,fixed),encoding='utf8')
rp=Path('reproduce.py')
s=rp.read_text()
if 'a549_saint_int_summary.csv' not in s:
    s=s.replace('        Path("results/biology/a549_empirical_background_summary.csv"),','''        Path("results/biology/a549_empirical_background_summary.csv"),
        Path("results/biology/a549_saint_int_summary.csv"),
        Path("results/biology/a549_saint_int_comparison.csv"),
        Path("results/biology/a549_saint_int_candidates.csv"),''')
    s=s.replace('    pd.DataFrame(records).to_csv(MANIFEST, index=False)','''    add_record(Path("data/saint_int_3_6.zip"),
               "https://sourceforge.net/projects/saint-apms/files/SAINTexpress_v3.6_Win64_binaries.zip/download",
               "2026-12-14", "saint_output")
    pd.DataFrame(records).to_csv(MANIFEST, index=False)''')
    s=s.replace('    shutil.copy2(MANIFEST, output / MANIFEST.name)','''    shutil.copy2(MANIFEST, output / MANIFEST.name)
    mode = "native executable and reference comparison" if os.environ.get("SAINTEXPRESS_INT") else "verified inputs and archived native results"
    print(f"SAINTexpress-int mode: {mode}", flush=True)''')
    rp.write_bytes(s.encode())
