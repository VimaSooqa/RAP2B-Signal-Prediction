from pathlib import Path
import pandas as pd,numpy as np
def prepare(source,root):
    a=pd.read_excel(source,sheet_name='A549')
    for state in ['GDP','GTP']:
        rows=a.loc[a.Bait.eq('RAP2B') & a.Qualifier.eq(state)].sort_values('Prey')
        assert rows.Prey.is_unique and not rows.Prey.str.contains(r'\s').any()
        bg=np.stack([np.asarray(x.split('|'),float) for x in rows['Background Values']])
        assert bg.shape==(len(rows),116) and np.isfinite(bg).all() and (bg.std(axis=1)>0).all()
        rng=np.random.default_rng(2027)
        for variant in ['base','reorder']:
            path=root/variant/state
            path.mkdir(parents=True,exist_ok=True)
            test='RAP2B_'+state
            controls=[f'BG{i:03}' for i in range(1,117)]
            with (path/'bait.txt').open('w',encoding='ascii',newline='\n') as f:
                print(test,test,'T',sep='\t',file=f)
                for b in controls:print(b,b,'C',sep='\t',file=f)
            with (path/'prey.txt').open('w',encoding='ascii',newline='\n') as pf,(path/'inter.txt').open('w',encoding='ascii',newline='\n') as f:
                for gene,y,ref in zip(rows.Prey,rows.NSAF,bg):
                    print(gene,0,gene,sep='\t',file=pf)
                    print(test,test,gene,format(10.0**y,'.12g'),sep='\t',file=f)
                    if variant=='reorder':ref=rng.permutation(ref)
                    for b,value in zip(controls,ref):
                        print(b,b,gene,format(10.0**float(value),'.12g'),sep='\t',file=f)
if __name__=='__main__':prepare(Path('../project/data/raw/kelly_table_2.xlsx'),Path('trial'))
