#!/usr/bin/env python3
"""Urdu translation rows that swallowed the translation of the next Arabic row(s) (the printed paragraph number «٦ -» stands inside the text while the next site row has no Urdu): split the text at those numbers and give each part to its own row. A split is made only when the number of markers = number of empty following rows AND every part shares a narrator name with the Arabic of its row. usage: split.py key [--write]"""
import json,re,os,sys,hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
key=sys.argv[1];W='--write' in sys.argv
s=open('coll/index.js',encoding='utf8').read();a=s.index('(')+1;b=s.rindex(')');reg=json.loads(s[a:b]);e=[x for x in reg if x['key']==key][0]
def load(lang):
    R={};per={}
    for fa,fb,f in e['files'][lang]:
        t=open('coll/'+f,encoding='utf8').read();j=json.loads(t[t.index('[['):t.rindex(']]')+2]);per[f]=j
        for r in j:R[r[0]]=r
    return R,per
ar,_=load('ar');ur,per=load('ur')
mk=re.compile(r'(?<![\d۰-۹٠-٩])[۰-۹0-9٠-٩]{1,5}\s*[-–]\s+')
MAP={ord(x):y for x,y in zip('كيىہۃةأإآےںؤئ','کییههااایںوی')}
def nz(t):
    t=re.sub('[\u064b-\u065f\u0670\u06d6-\u06ed\u0640]','',t)
    return t.translate(MAP)
def toks(t):return {w for w in re.findall(r'[\u0600-\u06ff]{3,}',nz(t)) if w not in ('حدثنا','بیان','کیا','کہا','نے','سے','قال','ثنا','انہوں','رسول','الله','اللہ','وسلم','علیہ','صلی')}
def share(arrow,urtext):
    A=toks(arrow[:300]);U=toks(urtext[:400]);return len(A&U)>=1
new={};done=skip=0;sk=[]
for i in sorted(ur):
    k=0
    while i+k+1 in ar and i+k+1 not in ur:k+=1
    if not k:continue
    t=ur[i][1];ms=list(mk.finditer(t))
    if len(ms)!=k:continue
    parts=[t[:ms[0].start()].strip()]+[t[m.end():(ms[j+1].start() if j+1<len(ms) else len(t))].strip() for j,m in enumerate(ms)]
    if all(parts) and all(share(ar[i+j][1],parts[j]) for j in range(k+1)):
        new[i]=parts;done+=1
    else:skip+=1;sk.append(i)
print(key,'split',done,'skipped(check failed)',skip,sk[:30])
if W:
    for f,j in per.items():
        a_,b_=[x for x in e['files']['ur'] if x[2]==f][0][:2];out=[]
        for r in j:
            out.append(r)
            if r[0] in new:
                p=new[r[0]];r[1]=p[0]
                for q in range(1,len(p)):out.append([r[0]+q,p[q]])
        j[:]=out
    nf=[]
    for fa,fb,f in e['files']['ur']:
        body='COLLDATA(%s,%s,%s);'%(json.dumps(key),json.dumps('ur'),json.dumps(per[f],ensure_ascii=False,separators=(',',':')))
        fn=re.sub(r'_[0-9a-f]{6}\.js$','_'+hashlib.md5(body.encode()).hexdigest()[:6]+'.js',f)
        open('coll/'+fn,'w',encoding='utf8').write(body)
        if fn!=f:os.remove('coll/'+f)
        nf.append([fa,fb,fn])
    e['files']['ur']=nf
    open('coll/index.js','w',encoding='utf8').write(s[:a]+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+s[b:])
