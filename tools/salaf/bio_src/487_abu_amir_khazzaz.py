#!/usr/bin/env python3
"""Writes tools/salaf/bio/487_abu_amir_khazzaz.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1283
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
 P('صالح بن رستم مزنی، ان کے آزاد کردہ، بصری، ابو عامر خزاز رحمہ اللہ۔ امام ذہبی نے انہیں امام اور محدث لکھا ہے۔ انہوں نے حسن بصری، عکرمہ، ابن ابی ملیکہ، یحییٰ بن ابی کثیر اور ایک جماعت سے روایت کی؛ ان سے یحییٰ قطان، ابن مہدی، ابو داود، سعید بن عامر ضبعی، عثمان بن عمر بن فارس، ابو نعیم اور دیگر نے روایت کی۔',[0,1,2]))
part('ائمہ کے اقوال',
 P('ابو داود سجستانی نے کہا: ثقہ ہیں۔ ابن عدی نے کہا: میرے نزدیک ان میں کوئی حرج نہیں، ان سے یحییٰ بن سعید نے روایت کی ہے۔ ابن معین نے کہا: ضعیف ہیں۔ ابو حاتم نے کہا: ان کی حدیث لکھی جاتی ہے۔ احمد نے کہا: وہ صالح الحدیث ہیں۔ امام ذہبی نے کہا: ان سے مسلم نے دلیل لی ہے۔',[3,4,5,6,7,8]))
part('وفات',
 P('ان کی وفات 150 سے اوپر چند سال بعد (بضع و خمسین و مائۃ) ہوئی؛ امام ذہبی نے سال متعین نہیں لکھا۔',[9]))
out=[{'replace':537,'ur':'ابو عامر خزاز صالح بن رستم رحمہ اللہ','ar':'أبو عامر الخزاز صالح بن رستم رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (7/23–25)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/487_abu_amir_khazzaz.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
