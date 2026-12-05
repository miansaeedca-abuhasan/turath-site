import sys,os;sys.path.insert(0,'.')
from ident import *
from extract import pages
D='/mnt/user-data/attachments/c78c1915-dfa8-5395-875d-805b90bb4e15/'
sv=json.load(open('/tmp/rbn/survey.json'));d=json.load(open('/tmp/rbn/ident.json'));out={}
for nm,v in sv.items():
    if nm in d and d[nm]:continue
    try:
        ps=pages(D+nm)
    except Exception as x:continue
    paras=[p for t in ps for p in t.split('\n') if len(p)>60]
    ents=[(0,p) for p in paras]
    if len(ents)<5:out[nm]=None;continue
    out[nm]=identify(ents,60)
    print(nm[-14:],out[nm][:2],flush=True)
json.dump(out,open('/tmp/rbn/ident2.json','w'),ensure_ascii=False)
