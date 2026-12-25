#!/usr/bin/env python3
"""Jami al-Aslayn (Quran + Sahihayn hadith in the margin) -> coll book `jamialaslayn` (owner 24-12-2026, file b714a0d2). usage: jamialaslayn.py <json>"""
import json,sys,hashlib
sys.path.insert(0,'tools/addbook/newlang');sys.path.insert(0,'tools/pages');import lib,align
KEY='jamialaslayn'
d=json.load(open(sys.argv[1],encoding='utf8'))
ad=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
rows=[];secs=[];pgv=[]
for h in d['hissay']:
    if secs: secs[-1][3]=len(rows)
    secs.append([len(secs)+1,h['unwan'],len(rows)+1,len(rows)+1,''])
    for p in h['safhat']:
        L=[]
        for b in p['blocks']:
            m=(b.get('matn') or '').strip()
            if not m: continue
            if b['qism']=='surkhi': L.append('§'+m)
            elif b['qism']=='hadith':
                t=m
                if b.get('ayah'): t='['+b['ayah']+'] '+t
                if b.get('hawala'): t+=' ('+b['hawala']+')'
                L.append(t)
            else: L.append(m)
        if not L: continue
        pg=int(p['safha'].translate(ad))
        rows.append([len(rows)+1,'\n'.join(L),'',{'v':pg}]);pgv.append((0,pg))
secs[-1][3]=len(rows)
fl=lib.write_files(KEY,'ar',rows)
pgfile,pgsz=align.write(KEY,[[r[0]] for r in rows],pgv)
entry={"ar":"جامع الأصلين: القرآن الكريم وبهامشه أحاديث الصحيحين","ur":"جامع الاصلین: قرآن کریم اور اس کے حاشیے میں صحیحین کی احادیث","en":"Jami al-Aslayn: the Noble Quran with the Hadith of the Two Sahihs in its margin",
"sub":{"ur":"تالیف: ڈاکٹر فخر الدین بن الزبیر المحسی","ar":"تأليف: أ.د. فخر الدين بن الزبير المحسي","en":"By Prof. Dr. Fakhr al-Din ibn al-Zubayr al-Mahsi"},
"sections":secs,"prose":True,"langs":["ar"],"count":len(rows),"grp":"ar","pg":pgfile,
"author":["mahsi","فخر الدين بن الزبير المحسي","ڈاکٹر فخر الدین بن الزبیر المحسی","Fakhr al-Din ibn al-Zubayr al-Mahsi",0],
"pub":{"ur":"سطور البحث العلمی للنشر والتوزیع","ar":"سطور البحث العلمي للنشر والتوزيع","en":"Sutur Scientific Research Publishing"}}
lib.register(KEY,entry,{'ar':fl},extra_files=[['coll/pg/'+pgfile,hashlib.md5(open('coll/pg/'+pgfile,'rb').read()).hexdigest()[:10],'coll/pg/'+pgfile,pgsz]])
print(len(rows),'rows',len(secs),'sections')
