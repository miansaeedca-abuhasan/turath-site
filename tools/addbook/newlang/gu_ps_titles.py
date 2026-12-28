#!/usr/bin/env python3
"""28-12-2026: owner's section_titles_translated.json (+ Muwatta file) -> secL gu / ps. Matches by (from,to) range."""
import sys,json
sys.path.insert(0,'tools/addbook/newlang')
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);R={e['key']:e for e in A}
def apply(key,items):
    B=R[key];T={(x['from'],x['to']):x for x in items};mx=max(x[0] for x in B['sections']);miss=0
    for lg,f in (('gu','title_gujarati'),('ps','title_pashto')):
        L=['']*mx
        for sec in B['sections']:
            t=T.get((sec[2],sec[3]))
            if not t or not t.get(f): miss+=1;continue
            if sec[0]>0: L[sec[0]-1]=t[f]
            else:
                if len(sec)<6: sec.append({})
                sec[5][lg]=t[f]
        B.setdefault('secL',{})[lg]=L
    print(key,len(B['sections']),'missing',miss)
d=json.load(open('/mnt/user-data/uploads/7916f69c-section_titles_translated.json'))
for k,n in (('muslim','صحیح مسلم (ترکی نسخہ)'),('abudawud','سنن ابو داود'),('tirmidhi','جامع ترمذی'),('shamail','شمائل ترمذی'),('nasai','سنن نسائی'),('ibnmajah','سنن ابن ماجہ')): apply(k,d[n]['sections'])
m=json.load(open('/mnt/user-data/uploads/076b9bb4-Muwatta_Imam_Malik_urdu_gujarati_pashto.json'));apply('muwattaansar',m['sections'])
open('coll/index.js','w',encoding='utf-8').write('COLLS('+__import__('lib').jd(A)+')')
