#!/usr/bin/env python3
"""English tab for Jami sub-books that lack it (owner 06-12-2026): fitan (text = Al-Jami al-Kamil's own English, content.translation.en of hadith b.jami[row]) and adabaali (same rows as adabaalien -> copy of its English file under key adabaali)."""
import json,subprocess,hashlib,re,os,sys
os.chdir(os.path.join(os.path.dirname(__file__),'..','..','..'))
js=r'''
const fs=require('fs');const want=new Set(JSON.parse(process.argv[1]));const out={};
global.TURATH_CHUNK=(i,a)=>{for(const h of a){if(want.has(h.num)){const t=h.content&&h.content.translation&&h.content.translation.en;if(t)out[h.num]=t.join("\n")}}};
for(const f of fs.readdirSync('data/h'))require('./data/h/'+f);
fs.writeFileSync('/tmp/jami_en.json',JSON.stringify(out))'''
reg_s=open('coll/index.js',encoding='utf8').read()
a=reg_s.index('(')+1;b=reg_s.rindex(')')
head,tail=reg_s[:a],reg_s[b:]
reg=json.loads(reg_s[a:b])
def entry(k):return [x for x in reg if x['key']==k][0]
def write(key,rows):
    body='COLLDATA(%s,"en",%s);'%(json.dumps(key),json.dumps(rows,ensure_ascii=False,separators=(',',':')))
    fn='%s_en_1_%s.js'%(key,hashlib.md5(body.encode()).hexdigest()[:6]);open('coll/'+fn,'w',encoding='utf8').write(body);return fn
# fitan
f=entry('fitan');ids=[int(v) for v in f['jami'].values()]
open('/tmp/want.json','w').write(json.dumps(ids))
subprocess.check_call(['node','-e',js,json.dumps(ids)])
en=json.load(open('/tmp/jami_en.json'))
rows=[];miss=[]
for k,v in sorted(f['jami'].items(),key=lambda x:int(x[0])):
    t=en.get(str(v))
    if not t:miss.append(k);continue
    rows.append([int(k),t])
print('fitan rows',len(rows),'missing',len(miss),miss[:10])
fn=write('fitan',rows)
f['langs']=['ar','ur','en'];f['files']['en']=[[1,f['count'],fn]]
# adabaali = adabaalien English
s=entry('adabaalien')['files']['en'][0][2]
src=open('coll/'+s,encoding='utf8').read()
d=json.loads(src[src.index(',',src.index(',')+1)+1:src.rindex(')')])
fn2=write('adabaali',d);a_=entry('adabaali');a_['langs']=['ar','ur','en'];a_['files']['en']=[[1,a_['count'],fn2]]
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
print(fn,fn2)
