#!/usr/bin/env python3
"""Writes tools/salaf/bio/493_aban_samaa.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1293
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
 P('ابان بن صمعہ انصاری بصری رحمہ اللہ۔ امام ذہبی نے انہیں بڑے محدثین میں سے لکھا ہے۔ کہا گیا کہ وہ عتبہ (غلام، جو زہد میں مشہور ہیں) کے والد ہیں۔',[0, 1]),
 P('انہوں نے اپنی والدہ کے واسطے سے سیدہ عائشہ رضی اللہ عنہا سے، اور عکرمہ، ابو الوازع جابر بن عمرو اور ایک جماعت سے روایت کی۔ ان سے یحییٰ قطان، ابو عاصم نبیل، محمد بن عبداللہ انصاری، سہل بن یوسف اور دوسروں نے روایت کی۔',[2, 3, 4]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین وغیرہ نے انہیں ثقہ کہا۔ احمد نے کہا: حدیث میں صالح ہیں۔ یحییٰ قطان نے کہا: ان میں تغیر آ گیا تھا۔ ابن مہدی نے کہا: میں ان سے ملا تو وہ بالکل اختلاط کا شکار ہو چکے تھے۔ ابن عدی نے کہا: ان پر عیب صرف بڑھاپے میں اختلاط کا لگایا گیا، انہیں ضعف کی طرف منسوب نہیں کیا گیا، کیونکہ جو کچھ وہ روایت کرتے ہیں اس کی مقدار درست ہے۔',[5, 6, 7, 8, 9, 10]),
 P('امام ذہبی نے لکھا: امام مسلم نے ان کی ایک متابعت روایت کی ہے۔',[14]))
part('وفات',
 P('ان کی وفات 153 ہجری میں ہوئی۔',[15]))
out=[{'replace':543,'ur':'ابان بن صمعہ انصاری رحمہ اللہ','ar':'أبان بن صمعة الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/493_aban_samaa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
