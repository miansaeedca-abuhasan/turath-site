#!/usr/bin/env python3
"""Adds Roman Urdu / Tamil / Indonesian / Turkish / German / Bosnian to Al-Adab al-Mufrad (`adab`) from the owner's Al_Adab_Al_Mufrad_Combined_All_Languages.zip (25-12-2026);
the «Sahih al-Adab al-Mufrad» translation of the same file is the second tab (`u2`), exactly as for Bengali/French (adab_merge.py). Needs /tmp/adab_pairs.json (row id -> combined number).
usage: adab_merge3.py <combined zip>"""
import json,sys,zipfile,re
sys.path.insert(0,'tools/addbook/newlang');import lib
Z=zipfile.ZipFile(sys.argv[1]);P=json.load(open('/tmp/adab_pairs.json'))
LG=(('rur','Roman_Urdu','roman_urdu'),('ta','Tamil','tamil'),('id','Indonesian','indonesian'),('tr','Turkish','turkish'),('de','German','german'),('bs','Bosnian','bosnian'))
s=open('coll/index.js',encoding='utf8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
B=[x for x in A if x['key']=='adab'][0];out={}
for lang,fn,key in LG:
    E={e['number']:e for e in json.loads(Z.read('Al_Adab_Al_Mufrad_Combined_%s.json'%fn))['entries']};rows=[]
    for rid in sorted(int(k) for k in P):
        e=E.get(P[str(rid)])
        if not e: continue
        t=(e.get(key) or '').strip()
        if not t: continue
        x=(e.get(key+'_sahih') or '').strip()
        rows.append([rid,t,'',{'u2':x}] if x else [rid,t])
    out[lang]=lib.write_files('adab',lang,rows)
    B['files'][lang]=[[a,b,n] for a,b,n,_,_ in out[lang]]
    if lang not in B['langs']: B['langs']=B['langs']+[lang]
    print(lang,len(rows),'rows',sum(1 for r in rows if len(r)>2),'with Sahih tab')
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8'));g=[x for x in o['groups'] if x['id']=='c_adab'][0]
g['f']=[f for f in g['f'] if not re.search(r'coll/adab_(%s)_'%'|'.join(l for l,_,_ in LG),f[0])]
for l,fl in out.items():
    for a,b,n,sz,h in fl: g['f'].append(['coll/'+n,h,'coll/'+n,sz])
g['b']=sum(f[3] for f in g['f']);open('offline.json','w',encoding='utf-8').write(lib.jd(o))
