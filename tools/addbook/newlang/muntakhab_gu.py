#!/usr/bin/env python3
"""Muntakhab Ahadith (Gujarati script) -> coll book `muntakhabahadithgu` (owner 24-12-2026). usage: muntakhab_gu.py <json>"""
import json,sys,re
sys.path.insert(0,'tools/addbook/newlang');import lib
KEY='muntakhabahadithgu'
d=json.load(open(sys.argv[1],encoding='utf8'));E=[e for e in d['entries'] if e['type']!='bibliography']+[e for e in d['entries'] if e['type']=='bibliography']
ar=[];gu=[];nn={};an=[];secs=[];flags=[]
prev=None;
for e in E:
    i=len(ar)+1
    key=(e.get('chapter'),e.get('section')) if e['type'] in('hadith','chapter_intro') else (e['type'],e.get('section'))
    if key!=prev:
        t=' — '.join(x for x in (e.get('chapter'),e.get('section')) if x) if e['type'] in('hadith','chapter_intro') else (e.get('section') or '')
        if e['type']=='bibliography': t='માખઝ (મરાજિઅ)'
        if secs: secs[-1][3]=i-1
        secs.append([len(secs)+1,t,i,i,''] );prev=key
    a=e.get('arabic') or '';g=e.get('gujarati') or ''
    tk=' '.join(x for x in (e.get('grading') or '',e.get('reference') or '') if x).strip()
    for f in e.get('flags') or []: flags.append((i,f))
    if e['type']=='hadith':
        ar.append([i,a]);gu.append([i,g,tk] if tk else [i,g]);an.append((i,e['number']))
    else:
        nn[str(i)]=1;ar.append([i,a]);gu.append([i,g or a])
secs[-1][3]=len(ar)
# printed-number runs
runs=[];
for i,n in an:
    if runs and runs[-1][0]+runs[-1][2]==i and runs[-1][1]+runs[-1][2]==n: runs[-1][2]+=1
    else: runs.append([i,n,1])
import re as _re
for _r in gu+ar:
    _r[1]=_re.sub(r"\n?Computerised By:.*?faridbook\.com","",_r[1],flags=_re.S)
fa=lib.write_files(KEY,'ar',ar);fg=lib.write_files(KEY,'gu',gu)
entry={"ar":"منتخب أحاديث (الغوجاراتية)","ur":"منتخب احادیث (گجراتی رسم الخط)","en":"Muntakhab Ahadith (Gujarati script)","gu":"મુન્તખબ અહાદીસ",
"sub":{"ur":"مولانا محمد یوسف کاندھلوی؛ ترتیب و ترجمہ: مولانا محمد سعد کاندھلوی","ar":"الشيخ محمد يوسف الكاندهلوي؛ ترتيب وترجمة: مولانا محمد سعد الكاندهلوي","en":"Maulana Muhammad Yusuf Kandhlawi; arranged and translated by Maulana Muhammad Saad Kandhlawi","gu":"મૌલાના મુહમ્મદ યૂસુફ કાંધલવી; તરતીબ વ તરજુમા: મૌલાના મુહમ્મદ સઅદ કાંધલવી"},
"sections":secs,"langs":["ar","gu"],"count":len(ar),"nn":nn,"an":{"_r":runs},"pnum":True,
"author":["kandhlawi","محمد يوسف الكاندهلوي","مولانا محمد یوسف کاندھلوی","Maulana Muhammad Yusuf Kandhlawi",1384]}
lib.register(KEY,entry,{'ar':fa,'gu':fg})
print('rows',len(ar),'hadith',len(an),'sections',len(secs),'flags',len(flags))
