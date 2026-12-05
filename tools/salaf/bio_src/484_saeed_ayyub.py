#!/usr/bin/env python3
"""Writes tools/salaf/bio/484_saeed_ayyub.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1277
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
 P('سعید بن ابی ایوب مقلاص خزاعی، ان کے آزاد کردہ، ابو یحییٰ مصری رحمہ اللہ۔ امام ذہبی نے انہیں امام، حافظ، ثقہ اور فقیہ لکھا ہے؛ ان کے والد کا نام مقلاص تھا اور وہ 100 ہجری میں پیدا ہوئے۔',[0,1,2]),
 P('انہوں نے ابو عقیل زہرہ بن معبد، یزید بن ابی حبیب، جعفر بن ربیعہ، عقیل بن خالد، عبدالرحیم بن میمون، کعب بن علقمہ اور ان کے طبقے سے روایت کی؛ وہ علم کے برتنوں میں سے تھے۔ ان سے ابن جریج (جو ان سے بڑے تھے)، ابن مبارک، عبداللہ بن وہب، ابو عبدالرحمن مقری، روح بن صلاح اور ایک جماعت نے روایت کی۔',[3,4,5]),
 P('یحییٰ بن معین اور دیگر نے ان کی توثیق کی۔',[6]))
part('وفات',
 P('ان کی وفات 161 ہجری میں ہوئی۔',[7]))
out=[{'replace':534,'ur':'سعید بن ابی ایوب خزاعی رحمہ اللہ','ar':'سعيد بن أبي أيوب الخزاعي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (7/16–17)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/484_saeed_ayyub.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
