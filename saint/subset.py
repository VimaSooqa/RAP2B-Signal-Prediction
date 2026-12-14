from pathlib import Path
import pandas as pd
a=pd.read_csv('../project/data/processed/a549_clean_long.csv')
for state in ['GDP','GTP']:
    x=a[(a.Bait=='RAP2B') & (a.Qualifier==state)]
    p=Path('trial/base')/state
    d=Path('trial/audited')/state
    d.mkdir(exist_ok=True,parents=True)
    (d/'bait.txt').write_bytes((p/'bait.txt').read_bytes())
    for name,i in [('prey.txt',0),('inter.txt',2)]:
        keep=set(x.Prey)
        (d/name).write_bytes(b''.join(r for r in (p/name).read_bytes().splitlines(True) if r.split(b'\t')[i].decode() in keep))
