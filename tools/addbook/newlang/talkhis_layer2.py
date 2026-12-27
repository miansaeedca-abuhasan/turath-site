#!/usr/bin/env python3
"""Talkhis/Jami translation layers for 13 languages (owner files 27-12-2026): sq bs zh nl fr de ha id kk kmr ckb ms ml.
usage: talkhis_layer2.py <json> [<json>...]   (same data/<code>N.js format as talkhis_layer.py; edits data/d1.js langs/langfiles). Then tools/rehash.py"""
import json,sys,re,hashlib
def j(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def lst(x):
    if isinstance(x,list): return [t for t in x if t]
    return [x] if x else []
KNOWN={'number','arabic'}
for fn in sys.argv[1:]:
    d=json.load(open(fn,encoding='utf8'));E=d['entries'];F=d['language']
    sfx=[k[5:] for k in E[0] if k.startswith('part_')][0];L={'ur-Latn':'rur'}.get(F,F)   # roman Urdu: file code ur-Latn / suffix _ru, site code rur
    tk=[k for k in E[0] if not k.endswith('_'+sfx) and k not in KNOWN]
    assert len(tk)==1,(L,tk);tk=tk[0]
    N=2100;files=[]
    for k in range(0,len(E),N):
        ch=E[k:k+N];o={}
        for e in ch:
            f={'part_'+L:e['part_'+sfx] or '','group_'+L:e['group_'+sfx] or '','chapter_'+L:e['chapter_'+sfx] or '','takhrij_'+L:e['takhrij_'+sfx] or ''}
            for x in('intro','intro_majmu','intro_kitab','buhuth'):
                v=e.get(x+'_'+sfx)
                if v: f[x+'_'+L]=v
            o[str(e['number'])]={'c':{'translation':lst(e[tk])},'f':f}
        body='TURATH_LANG("%s",%s);\n'%(L,j(o));name='data/%s%d.js'%(L,k//N+1);open(name,'w',encoding='utf8').write(body)
        files.append(name+'?h='+hashlib.md5(body.encode()).hexdigest()[:10])
    print(L,len(files),'files',sum(1 for e in E if lst(e[tk])),'with text')
    p='data/d1.js';t=open(p,encoding='utf8').read()
    p='data/d1.js';t=open(p,encoding='utf8').read()   # D.langs is NOT extended: it would create a virtual book jami_<code> per language
    m=re.search(r'"langfiles":(\{[^{}]*(?:\[[^\]]*\][^{}]*)*\})',t);lf=json.loads(m.group(1));lf[L]=files
    t=t.replace(m.group(1),j(lf),1);open(p,'w',encoding='utf8').write(t)
