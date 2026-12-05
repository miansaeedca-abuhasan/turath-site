#!/usr/bin/env python3
"""Writes tools/salaf/bio/522_mujaa.json (Siyar row 1343)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1343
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
 P('مجاعہ بن زبیر بصری رحمہ اللہ۔ امام ذہبی نے انہیں عمل کرنے والے علماء میں سے ایک لکھا ہے۔ ان کی کنیت ابو عبیدہ ہے اور ازدی ہیں۔',[0,3]),
 P('انہوں نے حسن، ابن سیرین، قتادہ، ابو زبیر اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے شعبہ، نضر بن شمیل، عبدالصمد بن عبدالوارث، عبداللہ بن رشید اور دوسرے لوگوں نے روایت کی۔',[2]))
part('اہل علم کے اقوال',
 P('شعبہ نے ایک بار ان کا ذکر کیا تو ان کی تعریف کی اور کہا: بہت روزے رکھنے والے، بہت قیام کرنے والے۔ ابن عدی نے کہا: وہ ان میں سے ہیں جن کی روایت قابل برداشت ہے اور ان کی حدیث لکھی جاتی ہے۔ دارقطنی نے کہا: ضعیف۔',[4,5,6]),
 P('امام ذہبی نے لکھا: ہمیں ان کی قتادہ وغیرہ سے حدیث کا ایک جزء ملا ہے۔ اور مجاعہ کے ساتھ حمزہ زیات کا ایک خواب جوڑ دیا گیا کہ انہوں نے ان سے سنا، اور یہ من گھڑت بات ہے۔',[7,8]))
out=[{'replace':572,'ur':'مجاعہ بن زبیر بصری رحمہ اللہ','ar':'مجاعة بن الزبير البصري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/522_mujaa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
