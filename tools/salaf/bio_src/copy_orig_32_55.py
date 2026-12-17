#!/usr/bin/env python3
import json,glob,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
M={32:919,33:920,34:917,35:921,37:911,38:922,39:929,40:912,41:923,42:924,43:925,44:926,45:927,46:913,47:914,48:915,49:916,50:928,51:931,52:933,53:935,55:936}
src={}
for f in glob.glob('tools/salaf/bio/9[1-3][0-9]_*.json'):
    for b in json.load(open(f,encoding='utf8')): src[b['replace']]=(f,b)
m={s[0]:s for s in json.load(open('tools/salaf/base/meta.json'))['sections']}
for o,n in M.items():
    f,b=src[n]; b=json.loads(json.dumps(b)); b['replace']=o
    b['ur']=m[o][1]; b['ar']=m[o][4]
    out='tools/salaf/bio/%03d_%s'%(o,os.path.basename(f).split('_',1)[1])
    json.dump([b],open(out,'w',encoding='utf8'),ensure_ascii=False,indent=1); print(o,'<-',n)
