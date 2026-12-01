#!/usr/bin/env python3
"""Per-gap check (as in shariah.py): between two consecutive printed numbers a<b with b-a-1 numbers missing, how many unnumbered narration starts stand there.
Prints, per book, the number of gaps whose missing numbers are exactly filled by unnumbered starts (= hadith the site is missing)."""
import os,re,sys,json,zipfile,html,io
os.chdir('/home/claude/turath-site');sys.path.insert(0,'tools/pages')
from align import epubs
tr=str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹','01234567890123456789')
DIA=re.compile(r'[ً-ْٰـ]');LET=re.compile(r'[^ء-ي]')
ST={'أخبرنا','حدثنا','وحدثنا','وأخبرنا','وأنا','حدثني','وحدثني','أخبرني','وأخبرني','أنبأنا','وأنبأنا','ثنا','نا','أنا','وثنا','ونا','فحدثنا','وأخبرناه','وحدثناه','أخبرناه','حدثناه'}
reg=open('coll/index.js',encoding='utf8').read();REG={x['key']:x for x in json.loads(reg[reg.index('COLLS(')+6:reg.rindex(')')])}
MAP=json.load(open('tools/pages/map.json')) if os.path.exists('tools/pages/map.json') else {}
E=epubs();only=set(sys.argv[1:])
for k,b in REG.items():
    if b.get('grp')!='ar' or (only and k not in only): continue
    eid=MAP.get(k) or (k[2:] if k[:2]=='sh' and k[2:].isdigit() else None)
    if not eid or eid not in E: continue
    f=E[eid][-1]
    try:
        z=zipfile.ZipFile(f) if isinstance(f,str) else zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(f[0]).read(f[1])))
        names=[n for n in z.namelist() if re.search(r'page_\d+_\d+\.xhtml$',n)]
    except Exception: continue
    if not names: continue
    names.sort(key=lambda n:tuple(int(x) for x in re.search(r'page_(\d+)_(\d+)',n).groups()))
    seq=[]   # ('n',num) or ('s',) starter
    for n in names:
        t=z.read(n).decode('utf8','ignore');body=t[t.find('<body>'):]
        for m in re.finditer(r'<p([^>]*)>(.*?)</p>',body,re.S):
            if 'text-center' in m.group(1): continue
            x=html.unescape(re.sub(r'<[^>]+>','',m.group(2))).strip()
            if not x: continue
            mm=re.match(r'^([٠-٩0-9]+)\s*[-–]\s*\S',x)
            if mm: seq.append(('n',int(mm.group(1).translate(tr))))
            elif DIA.sub('',x).split(' ')[0].strip(':،') in ST and len(LET.sub('',DIA.sub('',x)))>=45: seq.append(('s',))
    nums=[s[1] for s in seq if s[0]=='n']
    if len(nums)<50 or len(nums)<0.6*b['count']: continue
    fit=0;fitn=0;loose=0;a=None;run=0
    for s in seq:
        if s[0]=='s': run+=1
        else:
            if a is not None and run and 0<s[1]-a<10**6:
                miss=s[1]-a-1
                if miss==run: fit+=1;fitn+=run
                elif miss>0: loose+=run
            a=s[1];run=0
    print('%-10s rows %6d numbered %6d exact-fit gaps %4d (hadith %4d) other unnumbered %4d'%(k,b['count'],len(nums),fit,fitn,loose),flush=True)
