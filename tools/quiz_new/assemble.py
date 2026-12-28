#!/usr/bin/env python3
"""python3 tools/quiz_new/assemble.py <code> : builds quiz/data_<code>.js from /tmp/qt/<code>_NN.txt (16 chunks of 'N|text'); source = quiz/data_en.js unique strings."""
import json,re,subprocess,sys
c=sys.argv[1]
u=json.load(open('/tmp/q_en_unique.json'))
tr={}
for n in range(16):
    for l in open('/tmp/qt/%s_%02d.txt'%(c,n),encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,t=l.split('|',1);tr[int(i)]=t
miss=[i for i in range(len(u)) if i not in tr]
assert not miss,('missing',miss[:10],len(miss))
m={u[i]:tr[i] for i in range(len(u))}
src=open('quiz/data_en.js',encoding='utf8').read()
# data_en.js: QUIZDATA("en",{...})
j=src.index('{');body=src[j:src.rindex('})')+1]
d=json.loads(body)
out={}
for w,cats in d.items():
    out[w]={}
    for k,rows in cats.items():
        out[w][k]=[[m[x] for x in r[:-1]]+[r[-1]] for r in rows]
open('quiz/data_%s.js'%c,'w',encoding='utf8').write('QUIZDATA(%s,%s);\n'%(json.dumps(c),json.dumps(out,ensure_ascii=False,separators=(',',':'))))
print('ok',c)
