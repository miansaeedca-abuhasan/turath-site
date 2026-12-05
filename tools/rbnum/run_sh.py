import sys;sys.path.insert(0,'.')
from direct import *
from mapper import an_of
t=open(SITE+'coll/index.js',encoding='utf8').read()
C={c['key']:c for c in json.loads(t[t.index('COLLS(')+6:t.rindex(')')])}
d=json.load(open('/tmp/rbn/ident.json'));out={}
for nm,v in d.items():
    if not v or not v[0][0].startswith('sh') or v[0][0] not in C or 'ar' not in C[v[0][0]].get('files',{}):continue
    key=v[0][0];e=json.load(open('/tmp/rbn/'+nm+'.json'))
    try:rows=site_rows(C,key)
    except Exception as x:print(key,'rows err');continue
    ch,tot=align(e,rows);f=an_of(C[key])
    mis=sum(1 for n,r,c in ch if f(r)!=n)
    out[key]=dict(epub=nm,ents=len(e),rows=len(rows),mapped=len(ch),mis=mis,chain=[(n,rr) for n,rr,c in ch])
    print(key,len(e),len(rows),len(ch),mis,flush=True)
json.dump(out,open('/tmp/rbn/sh_summary.json','w'))
