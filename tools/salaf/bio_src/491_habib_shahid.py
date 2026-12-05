#!/usr/bin/env python3
"""Writes tools/salaf/bio/491_habib_shahid.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1288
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
S2=segs(row(1289));PG2=locate7(S2,40)
def fn2(sg):
    ps=[PG2[i][1] for i in sg];a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 7/%s}}'%(a if a==b else '%d–%d'%(a,b))
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 7/%s}}'%(a if a==b else '%d–%d'%(a,b))
def P2(t,sg): return t.rstrip()+fn2(sg)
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
 P('حبیب بن شہید بصری، قریبہ کے آزاد کردہ غلام، ابو محمد - اور کہا جاتا ہے: ابو شہید - رحمہ اللہ۔ امام ذہبی نے انہیں امام اور حجت لکھا ہے اور کہا کہ وہ بڑے علماء میں سے تھے اور ان کی تقریباً سو حدیثیں ہیں۔',[0, 4]))
part('اساتذہ اور شاگرد',
 P('انہوں نے زبیر بن عوام اور انس بن مالک رضی اللہ عنہما سے مرسلاً روایت کی، اور حسن بصری، میمون بن مہران، عمرو بن شعیب، ابن ابی ملیکہ اور ایک جماعت سے روایت کی۔ ان سے ان کے بیٹے ابراہیم، اسماعیل بن علیہ، یحییٰ قطان، ابو اسامہ، روح بن عبادہ، محمد بن عبداللہ انصاری اور بہت سے لوگوں نے روایت کی۔',[1, 2, 3]))
part('اقوال اور وفات',
 P('احمد بن حنبل نے ان کا ذکر کیا تو کہا: ثقہ، مامون۔ بعض نے ان کی وفات 145 ہجری میں بتائی اور کہا کہ انہوں نے چھیاسٹھ سال عمر پائی۔',[5, 6]))
part('حبیب بن شہید تجیبی',
 P2('اسی نام کا ایک اور شخص حبیب بن شہید تجیبی، ابو مرزوق مصری ہے۔ اس نے حنش بن عبداللہ صنعانی سے روایت کی اور عمر بن عبدالعزیز کے پاس وفد بن کر گیا؛ اس سے یزید بن ابی حبیب، جعفر بن ربیعہ اور سالم بن غیلان نے روایت کی۔ عجلی نے اسے ثقہ کہا اور اس کی وفات 109 ہجری میں ہوئی۔ امام ذہبی نے لکھا کہ بخاری اور ابن ابی حاتم نے ان دونوں کے درمیان فرق نہیں کیا۔',[0,1,2,3,4,5]))
out=[{'replace':541,'ur':'حبیب بن شہید بصری رحمہ اللہ','ar':'حبيب بن الشهيد البصري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/491_habib_shahid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
