#!/usr/bin/env python3
"""Scan every EPUB that belongs to an Arabic library book of the site: how many paragraphs start a hadith WITHOUT a printed number «N - » (they were left out of
the numbered rows).  usage: scan.py  -> prints key, site rows, numbered paragraphs, unnumbered narration starts, missing numbers"""
import os,re,sys,json,zipfile,html,glob
os.chdir('/home/claude/turath-site');sys.path.insert(0,'tools/pages')
from align import epubs
tr=str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹','01234567890123456789')
DIA=re.compile(r'[ً-ْٰـ]');LET=re.compile(r'[^ء-ي]')
ST={'أخبرنا','حدثنا','وحدثنا','وأخبرنا','وأنا','حدثني','وحدثني','أخبرني','وأخبرني','أنبأنا','وأنبأنا','ثنا','نا','أنا','وثنا','ونا','فحدثنا','وأخبرناه','وحدثناه','أخبرناه','حدثناه'}
reg=open('coll/index.js',encoding='utf8').read();REG={x['key']:x for x in json.loads(reg[reg.index('COLLS(')+6:reg.rindex(')')])}
MAP=json.load(open('tools/pages/map.json')) if os.path.exists('tools/pages/map.json') else {}
E=epubs();out=[]
for k,b in REG.items():
    if b.get('grp')!='ar': continue
    eid=MAP.get(k) or (k[2:] if k[:2]=='sh' and k[2:].isdigit() else None)
    if not eid or eid not in E: continue
    f=E[eid][-1]
    try:
        z=zipfile.ZipFile(f) if isinstance(f,str) else zipfile.ZipFile(f[0])
        names=[n for n in z.namelist() if re.search(r'page_\d+_\d+\.xhtml$',n)]
        if isinstance(f,tuple): z=zipfile.ZipFile(__import__('io').BytesIO(z.read(f[1]))); names=[n for n in z.namelist() if re.search(r'page_\d+_\d+\.xhtml$',n)]
    except Exception as e: continue
    if not names: continue
    names.sort(key=lambda n:tuple(int(x) for x in re.search(r'page_(\d+)_(\d+)',n).groups()))
    nums=[];st=0;tot=0
    for n in names:
        t=z.read(n).decode('utf8','ignore');body=t[t.find('<body>'):]
        for m in re.finditer(r'<p([^>]*)>(.*?)</p>',body,re.S):
            if 'text-center' in m.group(1): continue
            x=html.unescape(re.sub(r'<[^>]+>','',m.group(2))).strip()
            if not x: continue
            tot+=1
            mm=re.match(r'^([٠-٩0-9]+)\s*[-–]\s*\S',x)
            if mm: nums.append(int(mm.group(1).translate(tr)))
            elif DIA.sub('',x).split(' ')[0].strip(':،') in ST and len(LET.sub('',DIA.sub('',x)))>=45: st+=1
    s=set(nums);miss=(max(nums)-len(s)) if nums else 0
    out.append((k,b['count'],len(nums),st,miss,tot))
for o in sorted(out,key=lambda o:-o[3]): print('%-10s rows %6d numbered %6d unnumbered-starts %5d missing-numbers %5d paragraphs %6d'%o)
