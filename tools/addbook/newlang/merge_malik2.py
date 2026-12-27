#!/usr/bin/env python3
"""Owner 27-12-2026: Muwatta is ONE row (muwattaansar) but the layers fr ta id rur tr de bs lived only in the hidden old row `malik`.
Copy them onto the muwattaansar rows (pairing as in merge_malik.py: Arabic shingles, >=0.5 common)."""
import json,sys,re
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A}
def rows(k,l):
    r=[];[r.extend(m.load('coll/'+x[2])) for x in K[k]['files'][l]];return r
an,ma=rows('muwattaansar','ar'),rows('malik','ar')
E=[{'arabic':x[1],'bengali':''} for x in an]
P=m.gmatch(ma,E)
for k in list(P):
    x=m.sh(ma[k][1]);y=m.sh(an[P[k]][1])
    if not x or not y or len(x&y)/min(len(x),len(y))<0.5: del P[k]
inv={}
for k,j in sorted(P.items()): inv.setdefault(j,k)
B=K['muwattaansar'];o=json.load(open('offline.json',encoding='utf-8'));g=[x for x in o['groups'] if x['id']=='c_muwattaansar'][0]
for L in ['fr','ta','id','rur','tr','de','bs']:
    src={r[0]:r for r in rows('malik',L)};out=[]
    for j,r in enumerate(an):
        k=inv.get(j)
        if k is None: continue
        t=src.get(ma[k][0])
        if t and t[1]: out.append([r[0]]+list(t[1:]))
    fl=lib.write_files('muwattaansar',L,out);B['files'][L]=[[a,b,n] for a,b,n,_,_ in fl]
    if L not in B['langs']: B['langs'].append(L)
    g['f']=[x for x in g['f'] if not re.search(r'coll/muwattaansar_%s_'%L,x[0])]+[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in fl]
    print(L,len(out),'of',len(src))
g['b']=sum(x[3] for x in g['f'])
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o))
