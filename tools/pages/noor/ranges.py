#!/usr/bin/env python3
"""Tafsir Noor al-Huda (owner 09-12-2026): a row can run over several printed pages but the label showed only the page where its heading starts.
The contents give only the start page of every heading, so a row is known to end on the page where the NEXT row starts (or one page before it when that row begins at the
top of a page): the label now shows «176–179» = start page to the start page of the next row (same volume). Written as field `e` of coll/pg/tafsirnoor_*.js
(per row: end - start in base 36, empty = single page). Not exact for the last page (may be one page too many); exact page of each paragraph is not available for vols 5-15.
usage: python3 tools/pages/noor/ranges.py   (run from the repo root; then tools/rehash.py, sw.js bump)"""
import re,glob,json,os,hashlib
f=glob.glob('coll/pg/tafsirnoor_*.js')[0];s=open(f,encoding='utf8').read()
d=json.loads(s[s.index('(')+1:s.rindex(')')].split(',',1)[1])
def b36(n):
    r=''
    while n:r='0123456789abcdefghijklmnopqrstuvwxyz'[n%36]+r;n//=36
    return r or '0'
rows=[];x=0
for q in d['v'].split(','):
    if q=='x':rows.append(None);continue
    if q:x+=int(q,36)
    rows.append(x)
e=[]
for k,v in enumerate(rows):
    if v is None:e.append('');continue
    nx=next((w for w in rows[k+1:] if w is not None),None)
    j,p=divmod(v,100000)
    if nx is not None and nx//100000==j and nx%100000>p:
        n=nx%100000-p;e.append(b36(n))
    else:e.append('')
d['e']=','.join(e)
body='COLLPG("tafsirnoor",'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+');'
nf='tafsirnoor_%s.js'%hashlib.md5(body.encode()).hexdigest()[:6]
open('coll/pg/'+nf,'w',encoding='utf8').write(body);
if os.path.basename(f)!=nf:os.remove(f)
old=os.path.basename(f)
idx=open('coll/index.js',encoding='utf8').read().replace(old,nf);open('coll/index.js','w',encoding='utf8').write(idx)
o=json.load(open('offline.json',encoding='utf8'))
for g in o['groups']:
    for y in g['f']:
        if y[0]=='coll/pg/'+old:g['b']+=len(body.encode())-y[3];y[0]=y[2]='coll/pg/'+nf;y[1]=hashlib.md5(body.encode()).hexdigest()[:10];y[3]=len(body.encode())
open('offline.json','w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
print(nf,sum(1 for z in e if z),'rows with range of',len(rows))
