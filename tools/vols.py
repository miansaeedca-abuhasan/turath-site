#!/usr/bin/env python3
"""Owner 01-12-2026: multi-volume Urdu books get volume tabs on their contents page. Writes registry field `vols` = [[label, first section id], ...]
(sections from that id up to the next entry form the volume).  Sources: shuabimanur / dalailur = per-entry volume lists made from the owner's JSON files
(tools/vols_data/*.json, index = row id - 1); tabaqatur / seeratency / tazkiramuhaddithinur = the «جلد/حصہ …» start of the section titles.
Run after any rebuild of these books, then tools/rehash.py."""
import json,os,re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
by={e['key']:e for e in A}
def from_rows(key,lab):
    V=json.load(open('tools/vols_data/%s.json'%key));b=by[key];out=[];last=None
    for sc in b.sections if False else b['sections']:
        v=V[min(max(sc[2],1),len(V))-1]
        if v!=last: out.append([lab%v,sc[0]]);last=v
    b['vols']=out
RE=re.compile(r'^\s*(جلد|حصہ)\s+(\S+?)\s*[:—\-–]')
def from_titles(key):
    b=by[key];out=[];last=None
    for sc in b['sections']:
        m=RE.match(sc[1] or '')
        if m:
            lab=m.group(1)+' '+m.group(2)
            if lab!=last: out.append([lab,sc[0]]);last=lab
    if len(out)>1:
        out[0][1]=b['sections'][0][0];b['vols']=out
from_rows('shuabimanur','جلد %d');from_rows('dalailur','جلد %d')
for k in ('tabaqatur','seeratency','tazkiramuhaddithinur'): from_titles(k)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+json.dumps(A,ensure_ascii=False,separators=(',',':'))+')')
for k in ('shuabimanur','dalailur','tabaqatur','seeratency','tazkiramuhaddithinur'): print(k,by[k].get('vols'))
