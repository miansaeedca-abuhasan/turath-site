#!/usr/bin/env python3
"""Install prompts / update bar for the 30 interface languages of 28-12-2026. Marker /*NEWINST2*/ prevents a second run."""
import json,re
s=open('index.html',encoding='utf-8').read()
assert '/*NEWINST2*/' not in s
T={}
for l in open('tools/ui_new/inst1.txt',encoding='utf8'):
    p=l.rstrip('\n').split('|')
    if len(p)<14: continue
    c=p[0];v=p[1:]
    T[c]=([v[0],v[1]],[v[2],v[3]],[v[4],v[5]],[v[6],v[7],v[8]],[v[9],v[10]],[v[11],v[12]])
def addto(name,idx):
    global s
    m=re.search(r"(const %s=\{.*?)(\};\n)"%name,s,re.S);assert m,name
    body=m.group(1)
    for u,t in T.items():
        body+=",%s:%s"%(u,json.dumps(t[idx],ensure_ascii=False,separators=(',',':')))
    s=s[:m.start()]+body+m.group(2)+s[m.end():]
for n,i in [('GP',0),('IP',1),('DP',2),('DH',3),('PM',4)]: addto(n,i)
k="/*NEWINST*/"
assert s.count(k)==1
i=s.index(k)
j=s.rfind("}[ui]",0,i)
add=''.join(",%s:%s"%(u,json.dumps(t[5],ensure_ascii=False,separators=(',',':'))) for u,t in T.items())
s=s[:j]+add+s[j:]
s=s.replace(k,k+"/*NEWINST2*/",1)
open('index.html','w',encoding='utf-8').write(s);print('ok',len(T))
