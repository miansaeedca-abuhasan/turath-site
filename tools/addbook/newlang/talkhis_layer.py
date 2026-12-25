#!/usr/bin/env python3
"""Talkhis Al-Jami al-Kamil: Urdu text in Hindi / Gujarati script as language layers `hi` / `gu` (owner files 24-12-2026), same format as data/bn*.js.
usage: talkhis_layer.py hi <json> | gu <json>.  Then edit d1.js langs/langfiles (done by this script) and run tools/rehash.py."""
import json,sys,re,hashlib,os
L,fn=sys.argv[1],sys.argv[2]
d=json.load(open(fn,encoding='utf8'));E=d['entries']
tk='urdu_hindi' if L=='hi' else 'urdu_gujarati'
def j(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def lst(x):
    if isinstance(x,list): return [t for t in x if t]
    return [x] if x else []
N=2100;files=[]
for k in range(0,len(E),N):
    ch=E[k:k+N];o={}
    for e in ch:
        f={'part_'+L:e['part_'+L] or '','group_'+L:e['group_'+L] or '','chapter_'+L:e['chapter_'+L] or '','takhrij_'+L:e['takhrij_'+L] or ''}
        for x in('intro','intro_majmu','intro_kitab','buhuth'):
            v=e.get(x+'_'+L)
            if v: f[x+'_'+L]=v
        o[str(e['number'])]={'c':{'translation':lst(e[tk])},'f':f}
    body='TURATH_LANG("%s",%s);\n'%(L,j(o));name='data/%s%d.js'%(L,k//N+1);open(name,'w',encoding='utf8').write(body)
    files.append(name+'?h='+hashlib.md5(body.encode()).hexdigest()[:10]);print(name,len(body)//1000,'KB',len(ch))
p='data/d1.js';t=open(p,encoding='utf8').read()
m=re.search(r'"langs":\[([^\]]*)\]',t);ls=[x.strip('"') for x in m.group(1).split(',') if x]
if L not in ls: ls.append(L);t=t.replace(m.group(0),'"langs":['+','.join('"%s"'%x for x in ls)+']',1)
m=re.search(r'"langfiles":(\{.*?\}\})?',t);
m=re.search(r'"langfiles":(\{[^{}]*(?:\[[^\]]*\][^{}]*)*\})',t);lf=json.loads(m.group(1));lf[L]=files
t=t.replace(m.group(1),j(lf),1);open(p,'w',encoding='utf8').write(t)
