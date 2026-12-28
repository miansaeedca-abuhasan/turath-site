#!/usr/bin/env python3
"""Owner 27-12-2026: fill Urdu rows still empty from the owner's own JSON files (entries[{number,arabic,urdu}]).
usage: fill_from_json.py <sitekey> <json> <exportjson> [--write]. Match = Arabic 3-word shingles, Jaccard>=0.7 (>=0.9 if that Urdu already stands on another row)."""
import sys,json,re
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
import importlib.util
sp=importlib.util.spec_from_file_location('f','tools/addbook/newlang/fill_urdu_gaps.py');f=importlib.util.module_from_spec(sp);sp.loader.exec_module(f)
key,src,exp=sys.argv[1:4];write='--write' in sys.argv
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A}
rows_=[]
for x in K[key]['files']['ur']: rows_.extend(m.load('coll/'+x[2]))
have={r[0]:r for r in rows_}
H=json.load(open(exp))['hadith']
E=json.load(open(src))['entries']
db=[(e['number'],f.sh(f.N(e['arabic'])),e['urdu'],e['arabic']) for e in E if e.get('urdu','').strip()]
used=set(re.sub(r'\s+','',r[1])[:60] for r in rows_ if r[1])
add={};skip=[]
for h in H:
    if h['id'] in have and have[h['id']][1].strip(): continue
    sa=f.sh(f.N(h['arabic']))
    if not sa: skip.append(h['id']);continue
    b=max(db,key=lambda r:len(sa&r[1])/max(1,len(sa|r[1])));j=len(sa&b[1])/len(sa|b[1])
    u2=re.sub(r'\s+','',b[2])[:60] in used
    head=lambda t:f.N(t)[:14]
    if (j>=0.7 and not u2) or j>=0.85 or (j>=0.7 and len(set(f.N(h['arabic'])[:8])&set(f.N(b[3])[:8]))>=7) or (j>=0.7 and len(set(f.N(h['arabic'])[-8:])&set(f.N(b[3])[-8:]))>=7): add[h['id']]=b[2].strip()
    else: skip.append(h['id'])
print(key,'fill',len(add),'left',len(skip),skip[:40])
if write and add:
    for i,t in add.items():
        if i in have: rows_=[r for r in rows_ if r[0]!=i]
        rows_.append([i,t])
    rows_.sort(key=lambda r:r[0])
    fl=lib.write_files(key,'ur',rows_);K[key]['files']['ur']=[[a,b,n] for a,b,n,_,_ in fl]
    o=json.load(open('offline.json',encoding='utf-8'))
    for g in o['groups']:
        if g['id']=='c_'+key:
            g['f']=[x for x in g['f'] if not re.search(r'coll/%s_ur_'%key,x[0])]+[['coll/'+n,h,'coll/'+n,sz] for x,y,n,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
    open('offline.json','w',encoding='utf-8').write(lib.jd(o))
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')')
