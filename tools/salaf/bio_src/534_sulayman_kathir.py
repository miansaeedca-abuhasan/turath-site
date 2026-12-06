#!/usr/bin/env python3
"""Writes tools/salaf/bio/534_sulayman_kathir.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1362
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
 P('سلیمان بن کثیر عبدی بصری؛ امام ذہبی نے انہیں حافظ، مشہور امام اور ثقہ لکھا ہے۔ انہوں نے زہری، عمرو بن دینار اور حصین بن عبدالرحمن سے حدیث بیان کی۔',[0,1]),
 P('ان سے ان کے بھائی محمد بن کثیر، ابن مہدی، حبان، عفان، ابو سلمہ، سعید بن سلیمان واسطی اور دوسرے لوگوں نے روایت کی۔',[2]))
part('اہل علم کے اقوال',
 P('نسائی نے کہا: ان میں حرج نہیں، ان کی کنیت ابو داود ہے؛ اور زہری سے ان کی روایت میں کچھ کلام ہے۔ یحییٰ بن معین نے کہا: حدیث میں ضعیف ہیں۔',[3,4]),
 P('ذہلی نے کہا: وہ بصرہ میں رہے؛ زہری سے ان کی روایت میں اضطراب ہے، جب کہ زہری کے علاوہ دوسروں سے روایت میں وہ زیادہ پختہ ہیں۔ عقیلی نے انہیں «واسطی» نسبت دی اور کہا: حدیث میں مضطرب ہیں۔',[5,6]),
 P('عقیلی نے حصین اور حمید طویل سے ان کی چند احادیث کا ذکر کیا جن کی متابعت نہیں کی گئی، ان میں ضباعہ بنت زبیر رضی اللہ عنہا کی حدیث ہے کہ وہ نبی صلی اللہ علیہ وسلم کے پاس آئیں تو آپ نے انہیں (حج میں) شرط لگانے کا حکم دیا۔ امام ذہبی نے لکھا کہ یہ مضمون ابن عباس، جابر اور عائشہ رضی اللہ عنہم سے بھی صالح اسانید کے ساتھ آیا ہے۔',[7,8]),
 P('امام ذہبی نے کہا: مذکورہ سند غرابت کے باوجود صالح ہے، اور سلیمان حسن الحدیث ہیں، صحاح میں ان کی روایت لی گئی ہے، اور وہ زیادہ روایت کرنے والے نہیں۔',[9]))
part('وفات',
 P('ان کی وفات 163 ہجری میں ہوئی۔',[10]))
out=[{'replace':584,'ur':'سلیمان بن کثیر عبدی رحمہ اللہ','ar':'سليمان بن كثير العبدي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/534_sulayman_kathir.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
