#!/usr/bin/env python3
"""28-12-2026: owner's Nepali files (11 hadith books) -> layer ne only (Urdu untouched). usage: ne_layers.py <json> <sitekey>  (then tools/rehash.py)"""
import sys,json,re
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
KEY=sys.argv[2]
d=json.load(open(sys.argv[1],encoding='utf-8'));H={h['id']:h for h in d['hadith']}
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);B={e['key']:e for e in A}[KEY]
ar=set()
for x in B['files']['ar']: ar|={r[0] for r in m.load('coll/'+x[2])}
print(KEY,'file',len(H),'site',len(ar),'file not on site',len(set(H)-ar),'site not in file',len(ar-set(H)))
rows=[[i,H[i]['nepali'].strip()] for i in sorted(H) if i in ar and re.search(r'[\u0900-\u097F]',H[i]['nepali'])]   # a row with no Devanagari at all (Bukhari 2303: the file holds Arabic) is left without a Nepali text
fl=lib.write_files(KEY,'ne',rows)
B['files']['ne']=[[a,b,nm] for a,b,nm,_,_ in fl]
if 'ne' not in B['langs']: B['langs'].append('ne')
o=json.load(open('offline.json',encoding='utf-8'))
for g in o['groups']:
    if g['id']=='c_'+KEY:
        g['f']=[x for x in g['f'] if not re.search(r'coll/'+KEY+'_ne_',x[0])]+[['coll/'+nm,hh,'coll/'+nm,sz] for a,b,nm,sz,hh in fl];g['b']=sum(x[3] for x in g['f'])
open('offline.json','w',encoding='utf-8').write(lib.jd(o))
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');print(' rows',len(rows),'files',len(fl))
