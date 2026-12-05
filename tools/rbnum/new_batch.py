import sys,os,glob,json;sys.path.insert(0,'.')
from extract import entries,pages
from ident import *
out={}
for p in sorted(glob.glob('/tmp/epn/*.epub')):
    nm=os.path.basename(p)
    try:e,npg,hit=entries(p)
    except Exception as x:print(nm,'ERR');continue
    numbered=len(e)>=20 and hit>=0.3*npg
    if numbered:json.dump(e,open('/tmp/rbn/'+nm+'.json','w'),ensure_ascii=False)
    else:
        e=[(0,q) for t in pages(p) for q in t.split('\n') if len(q)>60]
    if len(e)<5:out[nm]=(numbered,None);continue
    out[nm]=(numbered,identify(e,50))
    print(nm,numbered,out[nm][1][:1],flush=True)
json.dump(out,open('/tmp/rbn/ident_new.json','w'),ensure_ascii=False)
