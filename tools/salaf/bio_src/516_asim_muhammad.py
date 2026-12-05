#!/usr/bin/env python3
"""Writes tools/salaf/bio/516_asim_muhammad.json (Siyar row 1331)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1331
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
 P('عاصم بن محمد بن زید بن عبداللہ بن عمر بن خطاب قرشی عدوی عمری مدنی رحمہ اللہ۔ امام ذہبی نے انہیں فقیہ اور (عمری) بھائیوں میں سے ایک لکھا ہے۔',[0]),
 P('انہوں نے اپنے والد سے روایت کی، نیز محمد بن کعب قرظی سے اور اپنے بھائی واقد سے۔',[1,2]),
 P('ان سے ابو نعیم، ابو الولید، علی بن جعد، احمد بن یونس، اسماعیل بن ابی اویس اور دوسرے لوگوں نے روایت کی۔',[3]))
part('اہل علم کے اقوال',
 P('ابو حاتم اور دوسرے علماء نے انہیں ثقہ کہا۔ امام ذہبی نے لکھا: صحاح کے مؤلفین نے ان سے دلیل لی ہے، اس لیے اس قول کی طرف توجہ نہیں کی جاتی کہ ہر وہ شخص جس کا نام عاصم ہو اس میں کمزوری ہوتی ہے۔',[4,5]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات سیر کے الفاظ میں «بضع و ستین و مائۃ» یعنی ایک سو ساٹھ کے بعد کے چند برسوں میں ہوئی؛ کوئی ایک سال صراحت سے نہیں لکھا۔',[6]))
out=[{'replace':566,'ur':'عاصم بن محمد عدوی رحمہ اللہ','ar':'عاصم بن محمد العدوي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/516_asim_muhammad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
