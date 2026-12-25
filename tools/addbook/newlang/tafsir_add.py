#!/usr/bin/env python3
"""Add tafsirs (source json: surahs[{surah,ayahs[{ayah,text}]}]) to quran/tafsir/.
usage: tafsir_add.py <key> <lang> <ur name> <en name> <json>
Consecutive ayahs with identical text become one passage [from,to,text]; parts of <=4.5 MB (UTF-8) by surah."""
import json,sys,re,os
key,lang,urn,enn,src=sys.argv[1:6]
d=json.load(open(src))
per={}
for s in d['surahs']:
    gs=[]
    for a in s['ayahs']:
        t=a['text'].strip()
        if not t: continue
        if gs and gs[-1][2]==t and gs[-1][1]==a['ayah']-1: gs[-1][1]=a['ayah']
        else: gs.append([a['ayah'],a['ayah'],t])
    per[s['surah']]=gs
parts=[];cur={};size=0
for sn in sorted(per):
    sz=len(json.dumps(per[sn],ensure_ascii=False).encode())
    if cur and size+sz>4500000: parts.append(cur);cur={};size=0
    cur[str(sn)]=per[sn];size+=sz
parts.append(cur)
for i,p in enumerate(parts,1):
    open(f'quran/tafsir/{key}_{i}.js','w').write('QTAFSIR("%s",%s)'%(key,json.dumps(p,ensure_ascii=False,separators=(',',':'))))
where={}
for i,p in enumerate(parts,1):
    for sn in p: where[sn]=i
s=open('quran/tafsir/index.js').read()
j=json.loads(s[s.index('(')+1:s.rindex(')')])
j['list']=[x for x in j['list'] if x['key']!=key]
ent={'key':key,'lang':lang,'ur':urn,'en':enn,'parts':len(parts),'where':where}
j['list'].append(ent)
open('quran/tafsir/index.js','w').write('QTAFSIRS('+json.dumps(j,ensure_ascii=False)+')')
print(key,len(parts),'parts',sum(len(v) for v in per.values()),'passages', [os.path.getsize(f'quran/tafsir/{key}_{i}.js') for i in range(1,len(parts)+1)])
