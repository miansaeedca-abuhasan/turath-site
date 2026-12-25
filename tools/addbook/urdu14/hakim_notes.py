#!/usr/bin/env python3
"""Mustadrak: the Dhahabi note «[التعليق - من تلخيص الذهبي]N - …» glued to the end of the Arabic row becomes a real footnote (mark (1) + notes box);
the Urdu note line loses its stray hadith number «١ -». Idempotent."""
import re,json,glob
TAG=re.compile(r'\s*\[التعليق - من تلخيص الذهبي\]\s*')
NUM=re.compile(r'^[0-9٠-٩۰-۹]+\s*-\s*')
n=0
for f in glob.glob('coll/hakim_ar_*.js'):
    s=open(f,encoding='utf8').read();a=s.index('[[');b=s.rindex(']]')+2
    rows=json.loads(s[a:b]);ch=False
    for r in rows:
        if not isinstance(r[1],str) or '[التعليق - من تلخيص الذهبي]' not in r[1]:continue
        parts=TAG.split(r[1]);main=parts[0].rstrip();notes=[NUM.sub('',p.strip()) for p in parts[1:] if p.strip()]
        if not notes:continue
        marks=''.join(' (%d)'%(k+1) for k in range(len(notes)))
        fn='\n'.join('(%d) من تلخيص الذهبي: %s'%(k+1,t) for k,t in enumerate(notes))
        ext=r[3] if len(r)>3 and isinstance(r[3],dict) else {}
        ext['fn']=fn
        r[1]=main+marks
        while len(r)<3:r.append('')
        if len(r)<4:r.append(ext)
        else:r[3]=ext
        ch=True;n+=1
    if ch:open(f,'w',encoding='utf8').write(s[:a]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+s[b:])
U=re.compile(r'(تعلیق \(تلخیص الذہبی سے\):\s*)[0-9٠-٩۰-۹]+\s*-\s*')
m=0
for f in glob.glob('coll/hakim_ur_*.js'):
    s=open(f,encoding='utf8').read();t=U.sub(r'\1',s)
    if t!=s:open(f,'w',encoding='utf8').write(t);m+=1
print(n,'arabic rows',m,'urdu files')
