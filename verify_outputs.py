"""Verify the generated data, splits, OOF predictions and source provenance."""
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from openpyxl import load_workbook

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
p = root / 'data/processed'
r = root / 'results'
model = pd.read_csv(p / 'a549_model_data.csv')
long = pd.read_csv(p / 'a549_audited_long.csv')
outer = pd.read_csv(r / 'validation/a549_outer_folds.csv')
inner = pd.read_csv(r / 'validation/a549_inner_folds.csv')
oof = pd.read_csv(r / 'models/a549_oof_predictions.csv')
config = json.loads((r / 'models/a549_model_configuration.json').read_text())
keys = ['gene', 'state']
baits = ['RAP1A', 'RAP1B', 'RAP2A', 'RAP2B']
features = ['x_RAP1A', 'x_RAP1B', 'x_RAP2A', 'state_indicator']
assert config['features'] == features and config['target'] == 'y_RAP2B'
assert set(model.columns) == set(keys + features[:3] + ['y_RAP2B', 'source_row_ids'])
assert not model.duplicated(keys).any()
assert np.isfinite(model[features[:3] + ['y_RAP2B']].to_numpy()).all()
assert not long.loc[long.exclusion_reason.eq('Included')].duplicated(['Prey','Qualifier','Bait']).any()
assert not outer.duplicated(keys).any()
assert outer.groupby('gene').outer_fold.nunique().eq(1).all()
assert set(outer.outer_fold) == set(range(1,6))
assert set(map(tuple,outer[keys].to_numpy())) == set(map(tuple,model[keys].to_numpy()))
for fold in range(1,6):
    train = outer.loc[outer.outer_fold.ne(fold)]
    test = outer.loc[outer.outer_fold.eq(fold)]
    val = inner.loc[inner.outer_fold.eq(fold)]
    assert set(train.gene).isdisjoint(test.gene)
    assert set(val.gene).isdisjoint(test.gene)
    assert not val.duplicated(keys).any()
    assert set(map(tuple,val[keys].to_numpy())) == set(map(tuple,train[keys].to_numpy()))
    assert val.groupby('gene').inner_fold.nunique().eq(1).all()
    assert set(val.inner_fold) == {1,2,3}
    for i in range(1,4):
        assert set(val.loc[val.inner_fold.eq(i),'gene']).isdisjoint(val.loc[val.inner_fold.ne(i),'gene'])
methods = {'Training Mean', 'Comparator Median', 'Ridge', 'Random Forest'}
assert set(oof.model) == methods
assert len(oof) == len(model)*len(methods)
assert not oof.duplicated(keys+['model']).any()
assert oof.groupby(keys).model.nunique().eq(len(methods)).all()
check = oof.merge(model[keys+['y_RAP2B']],on=keys,validate='many_to_one').merge(outer,on=keys,validate='many_to_one',suffixes=('','_expected'))
assert len(check)==len(oof)
assert check.outer_fold.eq(check.outer_fold_expected).all()
assert np.isfinite(check[['observed','prediction','residual']].to_numpy()).all()
assert np.allclose(check.observed,check.y_RAP2B,rtol=0,atol=1e-12)
assert np.allclose(check.residual,check.observed-check.prediction,rtol=0,atol=1e-12)
# Independent provenance check: all four numerical signals for every modelling row.
book=load_workbook(root/'data/raw/kelly_table_2.xlsx',read_only=True,data_only=True)
rows=book['A549'].values
headers=next(rows)
lookup={i:dict(zip(headers,row)) for i,row in enumerate(rows,start=2)}
book.close()
for row in model.itertuples(index=False):
    sources = json.loads(row.source_row_ids)
    assert set(sources) == set(baits)
    for bait, excel_row in sources.items():
        raw=lookup[int(excel_row)]
        assert (raw['Prey'],raw['Qualifier'],raw['Bait'])==(row.gene,row.state,bait)
        column='y_RAP2B' if bait=='RAP2B' else 'x_'+bait
        assert np.isclose(float(raw['NSAF']),getattr(row,column),rtol=0,atol=1e-12)
print(f'PASS: {len(model)} modelling rows; {model.gene.nunique()} genes; {4*len(model)} source signals; {len(oof)} OOF predictions.')
print('PASS: duplicate exclusion, finite inputs/targets, feature allowlist, gene grouping, OOF cardinality and residual identity.')
cards=pd.read_csv(r/'biology/a549_evidence_details.csv')
assert cards.gene.is_unique and len(cards)<=5
assert cards[['uniprot','protein','PMID','interpretation']].notna().all().all(), 'Missing evidence-card annotation; verify candidate selection and literature.'
print(f'PASS: {len(cards)} unique candidate rows with populated annotation fields (literature accuracy requires manual verification).')
