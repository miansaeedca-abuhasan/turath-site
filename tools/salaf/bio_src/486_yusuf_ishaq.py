#!/usr/bin/env python3
"""Writes tools/salaf/bio/486_yusuf_ishaq.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1282
def locate7(S,n=40,V=7):
    P=[p for p in load() if p[0]==V];cur=None
    for nn in (n,30,25):
        k0=NN(S[0])[:nn]
        for i,p in enumerate(P):
            if k0 in p[2]: cur=i;break
        if cur is not None: break
    out=[]
    for s in S:
        k=NN(s)[:n];f=None
        for i in range(cur,min(cur+60,len(P))):
            if k in P[i][2]: f=i;break
        if f is None: f=cur
        cur=f;out.append((P[f][0],P[f][1]))
    return out
S=segs(row(R));PG=locate7(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 7/%s}}'%(a if a==b else '%d–%d'%(a,b))
def P(t,sg): return t.rstrip()+fn(sg)
def FS(v,pg): return '{{الطبقات الکبریٰ، امام ابن سعد، %d/%s}}'%(v,pg)
def PS(t,v,pg): return t.rstrip()+FS(v,pg)
def FH(v,pg): return '{{حلیۃ الاولیاء، ابو نعیم اصبہانی، %d/%s}}'%(v,pg)
def PH(t,v,pg): return t.rstrip()+FH(v,pg)
def FI(v,pg): return '{{الاصابہ فی تمییز الصحابہ، حافظ ابن حجر، %d/%s}}'%(v,pg)
def PI(t,v,pg): return t.rstrip()+FI(v,pg)
def FT(v,pg): return '{{تاریخ الاسلام، امام ذہبی، %d/%s}}'%(v,pg)
def PT(t,v,pg): return t.rstrip()+FT(v,pg)
def FD(v,pg): return '{{تاریخ دمشق، امام ابن عساکر، %d/%s}}'%(v,pg)
def PD(t,v,pg): return t.rstrip()+FD(v,pg)
def FI(v,pg): return '{{الاصابہ فی تمییز الصحابہ، حافظ ابن حجر، %d/%s}}'%(v,pg)
def PI(t,v,pg): return t.rstrip()+FI(v,pg)
def FT(v,pg): return '{{تاریخ الاسلام، امام ذہبی، %d/%s}}'%(v,pg)
def PT(t,v,pg): return t.rstrip()+FT(v,pg)
N='ہم اس سند پر حکم نہیں لکھتے۔'
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
part('تعارف',
 P('یوسف بن اسحاق، امام ابو اسحاق سبیعی کے بیٹے رحمہ اللہ۔ انہوں نے اپنے والد، انہوں نے اپنے دادا سے، اور شعبی، محمد بن منکدر اور اپنے دادا سے روایت کی۔ ان سے ان کے چچا زاد اسرائیل اور عیسیٰ، ان کے بیٹے ابراہیم بن یوسف اور سفیان بن عیینہ نے روایت کی۔',[0,1,2]),
 P('سفیان بن عیینہ نے کہا: ابو اسحاق کی اولاد میں ان سے زیادہ حافظ کوئی نہ تھا۔ امام ذہبی نے لکھا: بعض لوگ انہیں ان کے دادا کی طرف منسوب کرتے ہیں اور ’’یوسف بن ابی اسحاق‘‘ کہتے ہیں۔',[3,4]))
part('وفات',
 P('ان کی وفات 157 ہجری میں کوفہ میں ہوئی۔',[5]))
out=[{'replace':536,'ur':'یوسف بن اسحاق سبیعی رحمہ اللہ','ar':'يوسف بن إسحاق السبيعي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (7/23–25)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/486_yusuf_ishaq.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
