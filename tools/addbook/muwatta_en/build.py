#!/usr/bin/env python3
"""English tab for Muwatta Malik (Ansar, Urdu) `muwattaansar` (owner 06-12-2026): each row whose Arabic matches (3-word shingle Jaccard >= 0.5, best match)
a row of the site's English book `malik` gets that row's English text. Rows without a match get no English. Matches: /tmp/enx/muwattaansar.json (from the alignment run in this script).
usage: python3 tools/addbook/muwatta_en/build.py"""
import json,re,os,subprocess,hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
js=r'''const fs=require('fs'),vm=require('vm');let reg;vm.runInNewContext(fs.readFileSync('coll/index.js','utf8'),{COLLS:a=>{reg=a}});
const out={};for(const [k,langs] of [['malik',['ar','en']],['muwattaansar',['ar']]]){const e=reg.find(x=>x.key==k);
 for(const lang of langs){let rows=[];for(const [a,b,f] of e.files[lang])vm.runInNewContext(fs.readFileSync('coll/'+f,'utf8'),{COLLDATA:(kk,l,r)=>rows.push(...r)});out[k+'|'+lang]=rows;}}
console.log(JSON.stringify(out))'''
d=json.loads(subprocess.check_output(['node','-e',js],text=True))
def norm(s):
    s=re.sub(r'[ً-ٰٟـۖ-ۭ]','',s)
    s=s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ى','ي').replace('ی','ي').replace('ک','ك')
    return ' '.join(re.findall(r'[ء-ي]+',s))
def sh(t):
    w=norm(t).split();return set(zip(w,w[1:],w[2:])) if len(w)>2 else set(w)
S=[(r[0],sh(r[1])) for r in d['malik|ar']];inv={}
for i,(_,s) in enumerate(S):
    for g in s:inv.setdefault(g,[]).append(i)
en={r[0]:r[1] for r in d['malik|en']}
rows=[]
for r in d['muwattaansar|ar']:
    s=sh(r[1]);cnt={}
    for g in s:
        for i in inv.get(g,()):cnt[i]=cnt.get(i,0)+1
    best=None;bj=0
    for i,c in cnt.items():
        j=c/(len(s)+len(S[i][1])-c)
        if j>bj:bj=j;best=i
    if best is not None and bj>=0.5 and S[best][0] in en and en[S[best][0]]:rows.append([r[0],en[S[best][0]]])
print('matched rows',len(rows),'of',len(d['muwattaansar|ar']))
reg_s=open('coll/index.js',encoding='utf8').read();a=reg_s.index('(')+1;b=reg_s.rindex(')')
head,tail=reg_s[:a],reg_s[b:];reg=json.loads(reg_s[a:b]);E=[x for x in reg if x['key']=='muwattaansar'][0]
body='COLLDATA("muwattaansar","en",%s)'%json.dumps(rows,ensure_ascii=False,separators=(',',':'))
fn='muwattaansar_en_1_%s.js'%hashlib.md5(body.encode()).hexdigest()[:6]
for f in os.listdir('coll'):
    if f.startswith('muwattaansar_en_'):os.remove('coll/'+f)
open('coll/'+fn,'w',encoding='utf8').write(body)
E['langs']=['ar','ur','en'];E['files']['en']=[[1,E['count'],fn]]
E['trn']=dict(E.get('trn') or {});E['trn']['en']='Aisha Bewley'
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
oj=json.load(open('offline.json'));g=[x for x in oj['groups'] if x['id']=='c_muwattaansar'][0]
g['f']=[x for x in g['f'] if '_en_' not in x[0]]
g['f'].append(['coll/'+fn,hashlib.md5(open('coll/'+fn,'rb').read()).hexdigest()[:10],'coll/'+fn,os.path.getsize('coll/'+fn)])
g['b']=sum(x[3] for x in g['f'])
json.dump(oj,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
print(fn)
