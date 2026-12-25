#!/usr/bin/env python3
"""Urdu rows that start with the translated chapter title («باب ۲: …» / «کتاب طہارت …») glued in front of the hadith: the title becomes its own «§» line and the hadith's printed number marker (۱۱۔ / ۲۶۳۳ -) is dropped. usage: headings.py key [--write]"""
import json,re,os,sys,hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
key=sys.argv[1];W='--write' in sys.argv
s=open('coll/index.js',encoding='utf8').read();a=s.index('(')+1;b=s.rindex(')');reg=json.loads(s[a:b]);e=[x for x in reg if x['key']==key][0]
START=re.compile(r'^(باب|کتاب|فصل)\b')
MK=re.compile(r'(?<=[۔؟:?\.])\s+([۰-۹0-9٠-٩]{1,5})\s*[-–۔\.]\s+')
BABN=re.compile(r'^باب\s*[۰-۹0-9]+\s*:')
def conv(t):
    if t.startswith('§'):   # repair: the author's own comment («ابو جعفر نے کہا: …») after the title is a paragraph, not part of the title
        first,_,rest=t.partition('\n');m=re.search(r'\s(ابو جعفر نے کہا)',first)
        if m and m.start()>6:return first[:m.start()].rstrip()+'\n'+first[m.start():].strip()+('\n'+rest if rest else '')
        return None
    if not START.match(t):return None
    m=None
    for x in MK.finditer(t[:900]):
        if x.start()>8:m=x;break
    if m:
        h=t[:m.start()].strip();body=t[m.end():].strip()
    elif BABN.match(t):
        i=t.find('۔',0,450)
        if i<0:return None
        h=t[:i+1].strip();body=t[i+1:].strip()
    else:return None
    if not body or len(h)<6 or len(h)>420 or re.search(r'بیان کیا|بیان کی|خبر دی|حدیث سنائی|ہم سے|ہمیں',h.split('ابو جعفر نے کہا')[0]):return None
    m2=re.search(r'\s(ابو جعفر نے کہا)',h)
    if m2 and m2.start()>6:return '§'+h[:m2.start()].rstrip()+'\n'+h[m2.start():].strip()+'\n'+body
    return '§'+h+'\n'+body
n=0;per={};ex=[]
for fa,fb,f in e['files']['ur']:
    t=open('coll/'+f,encoding='utf8').read();j=json.loads(t[t.index('[['):t.rindex(']]')+2])
    for r in j:
        c=conv(r[1])
        if c:
            n+=1;r[1]=c
            if len(ex)<3:ex.append(c[:160])
    per[f]=j
print(key,'headings split',n,ex)
if W and n:
    nf=[]
    for fa,fb,f in e['files']['ur']:
        body='COLLDATA(%s,%s,%s);'%(json.dumps(key),json.dumps('ur'),json.dumps(per[f],ensure_ascii=False,separators=(',',':')))
        fn=re.sub(r'_[0-9a-f]{6}\.js$','_'+hashlib.md5(body.encode()).hexdigest()[:6]+'.js',f)
        open('coll/'+fn,'w',encoding='utf8').write(body)
        if fn!=f:os.remove('coll/'+f)
        nf.append([fa,fb,fn])
    e['files']['ur']=nf
    open('coll/index.js','w',encoding='utf8').write(s[:a]+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+s[b:])
