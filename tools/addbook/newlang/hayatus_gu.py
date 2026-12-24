#!/usr/bin/env python3
"""Hayatus Sahaba (Gujarati script, 3 volumes) -> coll book `hayatussahabagu` (owner 24-12-2026).
usage: python3 tools/addbook/newlang/hayatus_gu.py <vol1.json> <vol2.json> <vol3.json>   (run from repo root; then tools/rehash.py, bump sw.js)"""
import json,re,sys,os
sys.path.insert(0,'tools/addbook/newlang');sys.path.insert(0,'tools/pages')
import lib,align
KEY='hayatussahabagu'
GD='૦૧૨૩૪૫૬૭૮૯'
def dig(s): return int(''.join(str(GD.index(c)) if c in GD else c for c in s))
rows=[];secs=[];pgv=[];flags=[]
for v,p in enumerate(sys.argv[1:4],1):
    d=json.load(open(p,encoding='utf8'));E=d['entries']
    start=len(rows)+1
    cur=None
    for e in E:
        pg=e['page'];L=[l for l in e['content'].split('\n')]
        h=(e.get('heading') or '').strip()
        out=[]
        for l in L:
            l2=l.strip()
            if not l2: continue
            if h and l2==h: out.append('§'+l2)
            else: out.append(l2)
        txt='\n'.join(out)
        # footnote marks [૧] -> (1)
        txt=re.sub(r'\[([૦-૯]+)\]',lambda m:'(%d)'%dig(m.group(1)),txt)
        fn=[]
        for i,f in enumerate(e.get('footnotes') or [],1): fn.append('(%d) %s'%(i,f.strip()))
        ext={'v':v*100000+pg}
        if fn: ext['fn']='\n'.join(fn)
        for f in e.get('flags') or []: flags.append((v,pg,f))
        rows.append([len(rows)+1,txt,'',ext]);pgv.append(None if pg==0 else (v,pg))
    # sections: groups of ~45 pages
    vr=[i for i in range(start,len(rows)+1)];k=0
    while k<len(vr):
        chunk=vr[k:k+45];a=rows[chunk[0]-1][3]['v']%100000;b=rows[chunk[-1]-1][3]['v']%100000
        first=next((l[1:] for r in chunk for l in rows[r-1][1].split('\n') if l.startswith('§')),'')
        t='ભાગ %d — પાના %d–%d'%(v,a or 1,b)+((' — '+first[:70]) if first else '')
        secs.append([len(secs)+1,t,chunk[0],chunk[-1],''])
        k+=45
print('rows',len(rows),'sections',len(secs),'flags',len(flags))
fl=lib.write_files(KEY,'gu',rows)
pgfile,pgsz=align.write(KEY,[[r[0]] for r in rows],pgv)
import hashlib
entry={"ar":"حياة الصحابة (الغوجاراتية)","ur":"حیاۃ الصحابہ (گجراتی رسم الخط)","en":"Hayatus Sahaba (Gujarati script)","gu":"હયાતુસ્સહાબા",
"sub":{"ur":"مولانا محمد یوسف کاندھلوی؛ لپی انتر: مولانا سلیمان مظاہری؛ نورانی کتاب خانہ","ar":"الشيخ محمد يوسف الكاندهلوي؛ نقل إلى الخط الغوجاراتي: مولانا سليمان مظاهري","en":"Maulana Muhammad Yusuf Kandhlawi; Gujarati transliteration: Maulana Sulaiman Mazahiri","gu":"મૌલાના મુહમ્મદ યૂસુફ કાંધલવી; લિપ્યંતર: મૌલાના સુલૈમાન મઝાહિરી"},
"sections":secs,"prose":True,"langs":["gu"],"count":len(rows),"pg":pgfile,
"author":["kandhlawi","محمد يوسف الكاندهلوي","مولانا محمد یوسف کاندھلوی","Maulana Muhammad Yusuf Kandhlawi",1384],
"pub":{"ur":"نورانی کتاب خانہ","ar":"نوراني كتاب خانه","en":"Noorani Kitab Khana"}}
lib.register(KEY,entry,{'gu':fl},extra_files=[['coll/pg/'+pgfile,hashlib.md5(open('coll/pg/'+pgfile,'rb').read()).hexdigest()[:10],'coll/pg/'+pgfile,pgsz]])
json.dump(flags,open('/tmp/hayatus_flags.json','w'),ensure_ascii=False,indent=0)
