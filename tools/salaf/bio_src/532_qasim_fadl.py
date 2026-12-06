#!/usr/bin/env python3
"""Writes tools/salaf/bio/532_qasim_fadl.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1360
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
 P('قاسم بن فضل، کنیت ابو مغیرہ، ازدی، حدانی، بصری؛ بنو حدان میں رہائش کی وجہ سے حدانی مشہور ہوئے۔ امام ذہبی رحمہ اللہ نے انہیں امام اور محدث لکھا ہے۔ ان کی پیدائش ولید کی خلافت میں ہوئی۔',[0,1]),
 P('انہوں نے محمد بن سیرین، ابو نضرہ، ثمامہ بن حزن قشیری، معاویہ بن قرہ، نضر بن شیبان، ابو جعفر محمد بن علی، سعید بن مہلب، نافع عمری اور ایک جماعت سے حدیث بیان کی۔ ان سے ابن مبارک، ابو داود، حیان بن علی، علی بن جعد، شیبان بن فروخ، عبدالرحمن بن مہدی، ابو نصر تمار اور بہت سے لوگوں نے روایت کی۔',[2,3]))
part('اہل علم کے اقوال',
 P('عبدالرحمن بن مہدی نے کہا: وہ ہمارے ثقہ مشائخ میں سے ہیں۔ علی بن مدینی نے کہا: میں نے یحییٰ بن سعید سے ان کا ذکر کیا تو انہوں نے ان کی تعریف کی۔',[4,5]),
 P('امام ذہبی نے لکھا: عقیلی نے انہیں اپنی کتاب «الضعفاء» میں ذکر کر کے درست نہیں کیا؛ انہوں نے صرف ابو سعید خدری رضی اللہ عنہ سے مروی اس حدیث کا ذکر کیا کہ ایک چرواہا بکریاں چرا رہا تھا، بھیڑیے نے ایک بکری پکڑ لی، چرواہے نے اسے چھڑا لیا تو بھیڑیے نے کہا: کیا تم اللہ سے نہیں ڈرتے؟ امام ذہبی نے لکھا کہ اس حدیث کو ترمذی نے صحیح کہا اور اسے مرفوع روایت کیا۔',[6,7,8]))
part('وفات',
 P('ان کی وفات 167 ہجری میں ہوئی، اور کہا گیا کہ 168 ہجری میں۔ امام ذہبی نے لکھا کہ ان کی کچھ عالی سندیں انہیں «المخلصیات» کے انتخاب میں ملیں۔',[9,10,11]))
out=[{'replace':582,'ur':'قاسم بن فضل حدانی رحمہ اللہ','ar':'القاسم بن الفضل الحداني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/532_qasim_fadl.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
