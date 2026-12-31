#!/usr/bin/env python3
"""Hayatus Sahaba in Bengali / Hindi / Pashto / Persian / Turkish (owner 31-12-2026) -> coll books hayatussahaba{bn,hi,ps,fa,tr}.
usage: python3 tools/addbook/newlang/hayat5.py <folder with the 21 JSON>  (repo root; then tools/rehash.py, bump sw.js)"""
import json,re,sys,os,glob,hashlib
sys.path.insert(0,'tools/addbook/newlang');sys.path.insert(0,'tools/pages')
import lib,align
D=sys.argv[1]
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹','0123456789')
DIG=str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩','01234567890123456789')
PRE=re.compile(r'^\s*[\(\[]?([0-9۰-۹٠-٩]+)[\)\]]?\s*[.\-–ـ:)]?\s*')
L={
'bn':dict(pat='Bengali_Vol',n=5,ar='حياة الصحابة (البنغالية)',ur='حیاۃ الصحابہ (بنگالی ترجمہ)',en='Hayatus Sahabah (Bengali)',nat='হায়াতুস্ সাহাবাহ্',mark='sup',
 sub=dict(ur='مولانا محمد یوسف کاندھلوی؛ بنگالی ترجمہ: حافظ مولانا محمد زبیر؛ دار الکتاب، ڈھاکہ',ar='الشيخ محمد يوسف الكاندهلوي؛ ترجمة بنغالية: حافظ مولانا محمد زبير',en='Maulana Muhammad Yusuf Kandhlawi; Bengali translation: Hafiz Maulana Muhammad Zubayr',bn='মাওলানা মুহাম্মদ ইউসুফ কান্ধলভী; অনুবাদ: হাফেয মাওলানা মুহাম্মদ যুবায়ের'),
 pub=dict(ur='دار الکتاب، ڈھاکہ',ar='دار الكتاب، دكا',en='Darul Kitab, Dhaka')),
'hi':dict(pat='Hindi_Vol',n=3,ar='حياة الصحابة (الهندية)',ur='حیاۃ الصحابہ (ہندی ترجمہ)',en='Hayatus Sahabah (Hindi)',nat='हयातुस्सहाबा',mark='sup',
 sub=dict(ur='مولانا محمد یوسف کاندھلوی؛ ہندی ترجمہ: احمد ندیم ندوی؛ ادارہ امپیکس، نئی دہلی',ar='الشيخ محمد يوسف الكاندهلوي؛ ترجمة هندية: أحمد نديم الندوي',en='Maulana Muhammad Yusuf Kandhlawi; Hindi translation: Ahmad Nadeem Nadwi',hi='मौलाना मुहम्मद यूसुफ़ कांधलवी; अनुवाद: अहमद नदीम नदवी'),
 pub=dict(ur='ادارہ امپیکس، نئی دہلی',ar='إدارة إمبكس، نيودلهي',en='Idara Impex, New Delhi')),
'ps':dict(pat='Pashto_Vol',n=3,ar='حياة الصحابة (البشتوية)',ur='حیاۃ الصحابہ (پشتو ترجمہ)',en='Hayatus Sahabah (Pashto)',nat='حیاة الصحابة',mark='paren',
 sub=dict(ur='مولانا محمد یوسف کاندھلوی؛ پشتو ترجمہ؛ مکتبہ عمر فاروق، پشاور',ar='الشيخ محمد يوسف الكاندهلوي؛ ترجمة بشتوية',en='Maulana Muhammad Yusuf Kandhlawi; Pashto translation',ps='مولانا محمد یوسف کاندهلوي؛ پښتو ژباړه'),
 pub=dict(ur='مکتبہ عمر فاروق، پشاور',ar='مكتبة عمر فاروق، بيشاور',en='Maktaba Umar Farooq, Peshawar')),
'fa':dict(pat='Persian_Vol',n=6,ar='حياة الصحابة (الفارسية)',ur='حیاۃ الصحابہ (فارسی ترجمہ)',en='Hayatus Sahabah (Persian)',nat='حیات صحابه',mark='brack',
 sub=dict(ur='مولانا محمد یوسف کاندھلوی؛ فارسی ترجمہ: مجیب الرحمن رحیمی؛ کتابخانہ عقیدہ',ar='الشيخ محمد يوسف الكاندهلوي؛ ترجمة فارسية: مجيب الرحمن (رحيمي)',en='Maulana Muhammad Yusuf Kandhlawi; Persian translation: Mujibur Rahman (Rahimi)',fa='مولانا محمد یوسف کاندهلوی؛ ترجمه: مجیب الرحمن (رحیمی)'),
 pub=dict(ur='کتابخانہ عقیدہ',ar='كتابخانه عقيده',en='Ketabkhaneh Aqeedeh')),
'tr':dict(pat='Turkish_Cild',n=4,ar='حياة الصحابة (التركية)',ur='حیاۃ الصحابہ (ترکی ترجمہ)',en='Hayatus Sahabah (Turkish)',nat="Hayâtü's-Sahâbe",mark='sup',
 sub=dict(ur='مولانا محمد یوسف کاندھلوی؛ ترکی ترجمہ: منصور کوچن کاغ، اوغوز قآن دمیر؛ یاسین یاینوی، استنبول',ar='الشيخ محمد يوسف الكاندهلوي؛ ترجمة تركية: منصور كوجينقاغ، أوغوز قان دمير',en='Maulana Muhammad Yusuf Kandhlawi; Turkish translation: Mansur Koçinkağ, Oğuz Kaan Demir',tr='Mevlânâ Muhammed Yusuf Kandehlevî; çeviri: Mansur Koçinkağ, Oğuz Kaan Demir'),
 pub=dict(ur='یاسین یاینوی، استنبول',ar='ياسين ياينوي، إسطنبول',en='Yasin Yayınevi, Istanbul')),
}
rep=[]
def build(code,c):
    fs=[sorted(glob.glob(D+'/*%s%d_*.json'%(c['pat'],v)))[0] for v in range(1,c['n']+1)]
    rows=[];pgv=[];secs=[]
    for v,p in enumerate(fs,1):
        E=json.load(open(p,encoding='utf8'))['entries'];start=len(rows)+1
        for e in E:
            pg=e['page'];h=(e.get('heading') or '').strip()
            out=[]
            for l in e['content'].split('\n'):
                l2=l.strip()
                if not l2: continue
                out.append('§'+l2 if h and l2==h else l2)
            txt='\n'.join(out)
            fns=[]
            for f in e.get('footnotes') or []:
                if isinstance(f,dict): n=int(f['marker'].translate(DIG)) if str(f.get('marker','')).translate(DIG).isdigit() else None;t=f['text'].strip()
                else:
                    m=PRE.match(f);n=int(m.group(1).translate(DIG)) if m else None;t=f[m.end():].strip() if m else f.strip()
                fns.append((n,re.sub(r'\s*\n\s*',' ',t)))
            nums={n for n,_ in fns if n is not None}
            if c['mark']=='sup': txt=re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹]+',lambda m:'(%d)'%int(m.group(0).translate(SUP)),txt)
            elif c['mark']=='brack': txt=re.sub(r'\[([0-9۰-۹]+)\]',lambda m:'(%d)'%int(m.group(1).translate(DIG)) if int(m.group(1).translate(DIG)) in nums else m.group(0),txt)
            elif c['mark']=='paren': txt=re.sub(r'\(([0-9۰-۹]+)\)',lambda m:'(%d)'%int(m.group(1).translate(DIG)) if int(m.group(1).translate(DIG)) in nums else m.group(0),txt)
            used={int(x) for x in re.findall(r'\((\d+)\)',txt)}
            if nums and not (nums<=used): rep.append('%s v%d p%s: notes %s marks %s'%(code,v,pg,sorted(nums),sorted(used&nums)))
            ext={'v':v*100000+pg}
            if fns: ext['fn']='\n'.join(('(%d) %s'%(n,t)) if (n is not None and n in used) else t for n,t in fns)
            rows.append([len(rows)+1,txt,'',ext]);pgv.append(None if pg==0 else (v,pg))
        vr=list(range(start,len(rows)+1));k=0
        while k<len(vr):
            ch=vr[k:k+45];a=rows[ch[0]-1][3]['v']%100000;b=rows[ch[-1]-1][3]['v']%100000
            first=next((l[1:] for r in ch for l in rows[r-1][1].split('\n') if l.startswith('§')),'')
            secs.append([len(secs)+1,'%d — %d–%d'%(v,a or 1,b)+((' — '+first[:70]) if first else ''),ch[0],ch[-1],''])
            k+=45
    key='hayatussahaba'+code
    fl=lib.write_files(key,code,rows)
    pgfile,pgsz=align.write(key,[[r[0]] for r in rows],pgv)
    entry={"ar":c['ar'],"ur":c['ur'],"en":c['en'],code:c['nat'],"sub":c['sub'],"sections":secs,"prose":True,"langs":[code],"count":len(rows),"pg":pgfile,
     "author":["kandhlawi","محمد يوسف الكاندهلوي","مولانا محمد یوسف کاندھلوی","Maulana Muhammad Yusuf Kandhlawi",1384],"pub":c['pub']}
    lib.register(key,entry,{code:fl},extra_files=[['coll/pg/'+pgfile,hashlib.md5(open('coll/pg/'+pgfile,'rb').read()).hexdigest()[:10],'coll/pg/'+pgfile,pgsz]])
    print(key,len(rows),'rows',len(secs),'secs')
for code,c in L.items(): build(code,c)
open('/tmp/hayat5_report.txt','w').write('\n'.join(rep));print('mismatch',len(rep))
