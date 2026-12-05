"""Execute in a new directory without overwriting existing project results."""
import hashlib
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
import pandas as pd

root=Path(__file__).resolve().parent
out=root/'reproduced'
if out.exists():
    raise SystemExit('reproduced/ already exists; rename or remove it manually before another clean run.')
source=root/'data/raw/kelly_table_2.xlsx'
expected='1eb54f74e672604e72328d9e171831890057aabcdd787e67f1628345a67c4b14'
assert hashlib.sha256(source.read_bytes()).hexdigest()==expected, 'Input SHA-256 differs; review provenance.'
(out/'data/raw').mkdir(parents=True)
shutil.copy2(source,out/'data/raw/kelly_table_2.xlsx')
shutil.copy2(root/'rap2b_analysis.ipynb',out/'rap2b_analysis.ipynb')
log=out/'reproduction_log.txt'
with log.open('w',encoding='utf-8') as f:
    print('Started:',datetime.now().astimezone().isoformat(),file=f,flush=True)
    # Install a private kernelspec so nbconvert uses this exact Python interpreter.
    prefix=out/'.kernel'
    subprocess.run([sys.executable,'-m','ipykernel','install','--prefix',str(prefix),'--name','rap2b-reproduction'],check=True,stdout=f,stderr=subprocess.STDOUT)
    env={**os.environ,'JUPYTER_PATH':str(prefix/'share/jupyter')+os.pathsep+os.environ.get('JUPYTER_PATH','')}
    result=subprocess.run([sys.executable,'-m','nbconvert','--to','notebook','--execute','rap2b_analysis.ipynb','--output','rap2b_analysis_executed.ipynb','--ExecutePreprocessor.timeout=-1','--ExecutePreprocessor.kernel_name=rap2b-reproduction'],cwd=out,env=env,stdout=f,stderr=subprocess.STDOUT)
    if result.returncode:
        raise SystemExit(f'Notebook failed; see {log}')
    result=subprocess.run([sys.executable,str(root/'verify_outputs.py'),str(out)],stdout=f,stderr=subprocess.STDOUT)
    if result.returncode:
        raise SystemExit(f'Output validation failed; see {log}')
    files=['validation/a549_outer_folds.csv','validation/a549_inner_folds.csv','metrics/a549_model_comparison.csv','biology/a549_evidence_candidates.csv']
    for rel in files:
        if not (root/'results'/rel).exists():
            raise SystemExit(f'Original reference results missing: {rel}. Clean run exists but reproduction is not established.')
        a=pd.read_csv(root/'results'/rel); b=pd.read_csv(out/'results'/rel)
        try:
            pd.testing.assert_frame_equal(a,b,check_dtype=False,check_exact=False,rtol=1e-9,atol=1e-10)
        except AssertionError as e:
            print('DIFFERENCE:',rel,str(e),file=f)
            raise SystemExit(f'Results differ: {rel}. See {log}.')
        print('MATCH:',rel,file=f)
    print('PASS: clean run and reference comparisons.',file=f)
print(f'Clean reproduction successful. See {log}')
