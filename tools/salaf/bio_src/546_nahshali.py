#!/usr/bin/env python3
"""Writes tools/salaf/bio/546_nahshali.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1388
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
 P('ابو بکر نہشلی کوفی؛ امام ذہبی نے انہیں کوفہ کے علماء میں سے لکھا ہے۔ ان کے نام میں کئی اقوال ہیں اور وہ صرف اپنی کنیت سے پہچانے جاتے ہیں؛ سب سے درست قول کے مطابق ان کا نام عبداللہ ہے۔ وکیع ان کے بارے میں کہتے تھے: ہمیں ابو بکر بن عبداللہ بن ابی قطاف نے حدیث بیان کی۔',[0,1,5,6]),
 P('انہوں نے ابو بکر بن ابی موسیٰ اشعری، عبدالرحمن بن اسود نخعی، حبیب بن ابی ثابت، زیاد بن علاقہ اور ایک جماعت سے حدیث بیان کی۔ ان سے ابن مہدی، بہز بن اسد، عون بن سلام، یحییٰ بن عبدالحمید، جبارہ بن مغلس اور دوسرے لوگوں نے روایت کی۔',[2,3]))
part('اہل علم کے اقوال',
 P('امام احمد اور یحییٰ بن معین نے انہیں ثقہ کہا۔ ابن حبان نے ان پر کلام کیا اور کہا: وہ نیک، فاضل بزرگ تھے مگر ان پر سخت زہد غالب آ گیا، یہاں تک کہ وہ وہم کرتے اور انہیں پتا نہ چلتا، غلطی کرتے اور سمجھتے نہ تھے، اس لیے ان سے حجت پکڑنا باطل ہو گیا۔',[4,7]),
 P('امام ذہبی نے اس کے جواب میں کہا: بلکہ وہ صدوق ہیں، امام مسلم وغیرہ نے ان سے حجت پکڑی ہے۔',[8]),
 P('احمد بن یونس نے کہا: ابو بکر نہشلی نیک آدمی تھے، بیماری میں نماز کے لیے اچھل کر کھڑے ہونے کی کوشش کرتے لیکن کھڑے نہ ہو پاتے؛ ان سے کہا جاتا تو فرماتے: میں اپنا صحیفہ لپیٹنے (یعنی زندگی ختم ہونے) سے پہلے جلدی کرتا ہوں۔',[9]))
part('وفات',
 P('لوگوں نے کہا کہ ان کی وفات 166 ہجری میں ہوئی، رحمہ اللہ۔',[10]))
out=[{'replace':596,'ur':'ابو بکر نہشلی رحمہ اللہ','ar':'أبو بكر النهشلي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/546_nahshali.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
