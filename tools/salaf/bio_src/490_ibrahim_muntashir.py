#!/usr/bin/env python3
"""Writes tools/salaf/bio/490_ibrahim_muntashir.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1287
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
 P('ابراہیم بن محمد بن منتشر بن اجدع ہمدانی کوفی رحمہ اللہ۔ امام ذہبی نے انہیں دین کے ائمہ میں سے اور پختہ علم والوں میں سے لکھا ہے۔ ان کے دادا منتشر مسروق (مشہور تابعی) کے بھائی ہیں۔',[0, 1]),
 P('انہوں نے اپنے والد اور ایک جماعت سے روایت کی؛ ان کی حدیثیں تھوڑی ہیں۔ ان سے شعبہ، سفیان ثوری، ابو عوانہ اور ایک جماعت نے روایت کی۔',[2, 3, 4]))
part('تعریف',
 P('جعفر احمر نے کہا: وہ اپنے زمانے میں کوفہ میں ہماری دیکھی ہوئی بہترین ہستیوں میں سے تھے۔ امام ذہبی نے کہا: وہ اللہ سے لو لگانے والے، دین دار، ثقہ اور زاہد تھے۔',[5, 6]))
part('روایت اور مقام',
 P('امام ذہبی نے لکھا: ان سے جماعت (صحاح ستہ والوں) نے روایت لی؛ وہ جلد وفات پا گئے تھے اور مناسب تھا کہ ان کا ذکر پچھلے طبقے میں کیا جاتا۔ نیز لکھا: میں نے ان کی کسی صحابی سے کوئی روایت نہیں دیکھی۔ ان کی وفات کا سال ان ماخذ میں نہیں لکھا۔',[7, 8]))
out=[{'replace':540,'ur':'ابراہیم بن محمد بن منتشر ہمدانی رحمہ اللہ','ar':'إبراهيم بن محمد بن المنتشر الهمداني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/490_ibrahim_muntashir.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
