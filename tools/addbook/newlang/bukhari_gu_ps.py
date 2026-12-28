#!/usr/bin/env python3
"""Owner 27-12-2026: Sahih Bukhari file with Urdu + Gujarati (Urdu words in Gujarati script) + Pashto, 7580 hadith (same ids as the site).
Urdu: empty rows filled and the 108 rows that an earlier DB fill had written are replaced by the owner's text; gu / ps layers added.
usage: bukhari_gu_ps.py <json>"""
import sys,json,re
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
d=json.load(open(sys.argv[1],encoding='utf-8'));H={h['id']:h for h in d['hadith']}
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A};B=K['bukhari']
rows=[]
for x in B['files']['ur']: rows.extend(m.load('coll/'+x[2]))
have={r[0]:r for r in rows};n=0;rep=0
for i,h in H.items():
    u=h['urdu'].strip()
    if not u: continue
    if i not in have: rows.append([i,u]);n+=1
    elif not have[i][1].strip(): have[i][1]=u;n+=1
    elif re.sub(r'\s+','',have[i][1])!=re.sub(r'\s+','',u): have[i][1]=u;rep+=1
rows.sort(key=lambda r:r[0]);print('urdu filled',n,'replaced',rep,'rows',len(rows))
FL={'ur':lib.write_files('bukhari','ur',rows)}
for lg,k in (('gu','gujarati'),('ps','pashto')):
    FL[lg]=lib.write_files('bukhari',lg,[[i,H[i][k].strip()] for i in sorted(H) if H[i][k].strip()])
for lg,fl in FL.items(): B['files'][lg]=[[a,b,nm] for a,b,nm,_,_ in fl]
for lg in ('gu','ps'):
    if lg not in B['langs']: B['langs'].append(lg)
o=json.load(open('offline.json',encoding='utf-8'))
for g in o['groups']:
    if g['id']=='c_bukhari':
        g['f']=[x for x in g['f'] if not re.search(r'coll/bukhari_(ur|gu|ps)_',x[0])]+[['coll/'+nm,hh,'coll/'+nm,sz] for fl in FL.values() for a,b,nm,sz,hh in fl];g['b']=sum(x[3] for x in g['f'])
open('offline.json','w',encoding='utf-8').write(lib.jd(o))
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')')
