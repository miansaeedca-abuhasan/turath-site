#!/usr/bin/env python3
"""Writes tools/salaf/bio/540_ubaydullah_iyad.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1376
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
 P('عبیداللہ بن ایاد بن لقیط سدوسی، کنیت ابو سلیل، کوفی؛ امام ذہبی نے انہیں محدث لکھا ہے۔ انہوں نے اپنے والد اور کلیب بن وائل سے حدیث بیان کی۔',[0,1]),
 P('ان سے ابن مبارک، عبدالرحمن بن مہدی، سعید بن منصور، یحییٰ بن یحییٰ، احمد بن عبداللہ بن یونس، جعفر بن حمید اور دوسروں نے روایت کی۔ وہ اپنی قوم کے عریف (نگران و سردار) تھے۔',[2]))
part('اہل علم کے اقوال',
 P('یحییٰ بن معین وغیرہ نے انہیں ثقہ کہا، اور امام مسلم وغیرہ نے ان سے حجت پکڑی۔ امام ذہبی نے کہا: وہ قوی الحدیث ہیں۔ ابن قانع نے کہا: ان کی بعض روایات ایک صحیفہ (کتاب) سے ہیں۔',[3,4,5,6]))
part('وفات',
 P('امام ذہبی نے کہا: ان کی وفات 169 ہجری میں ہوئی۔',[7]))
out=[{'replace':590,'ur':'عبید اللہ بن ایاد سدوسی رحمہ اللہ','ar':'عبيد الله بن إياد السدوسي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/540_ubaydullah_iyad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
