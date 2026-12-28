#!/usr/bin/env python3
"""Owner 27-12-2026: Sahih Muslim file -> gu / ps layers only (Urdu untouched, as for Bukhari). usage: muslim_gu_ps.py <json> <sitekey>"""
import sys,json,re
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
KEY=sys.argv[2]
d=json.load(open(sys.argv[1],encoding='utf-8'));H={h['id']:h for h in d['hadith']}
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);B={e['key']:e for e in A}[KEY]
ar=set()
for x in B['files']['ar']: ar|={r[0] for r in m.load('coll/'+x[2])}
print('file',len(H),'site',len(ar),'file not on site',len(set(H)-ar),'site not in file',len(ar-set(H)))
FL={}
for lg,k in (('gu','gujarati'),('ps','pashto')):
    FL[lg]=lib.write_files(KEY,lg,[[i,H[i][k].strip()] for i in sorted(H) if i in ar and H[i][k].strip()])
    B['files'][lg]=[[a,b,nm] for a,b,nm,_,_ in FL[lg]]
    if lg not in B['langs']: B['langs'].append(lg)
o=json.load(open('offline.json',encoding='utf-8'))
for g in o['groups']:
    if g['id']=='c_'+KEY+'':
        g['f']=[x for x in g['f'] if not re.search(r'coll/'+KEY+'_(gu|ps)_',x[0])]+[['coll/'+nm,hh,'coll/'+nm,sz] for fl in FL.values() for a,b,nm,sz,hh in fl];g['b']=sum(x[3] for x in g['f'])
open('offline.json','w',encoding='utf-8').write(lib.jd(o))
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')')
