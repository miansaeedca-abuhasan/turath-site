#!/usr/bin/env python3
"""Writes tools/salaf/bio/481_abu_umays.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1274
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
 P('عتبہ بن عبداللہ بن عتبہ بن عبداللہ بن مسعود ہذلی مسعودی کوفی، ابو العمیس رحمہ اللہ۔ وہ صحابی رسول سیدنا عبداللہ بن مسعود رضی اللہ عنہ کے پوتے کے بیٹے اور محدث عبدالرحمن مسعودی کے بھائی ہیں۔',[0]),
 P('انہوں نے شعبی، ابن ابی ملیکہ، قیس بن مسلم، عون بن ابی جحیفہ اور ایک جماعت سے روایت کی؛ ان سے وکیع، ابو اسامہ، جعفر بن عون، ابو نعیم اور دیگر نے روایت کی۔ احمد بن حنبل نے ان کی توثیق کی اور امام ذہبی نے کہا: وہ بڑے علماء میں سے تھے۔',[1,2,3]),
 P('عباس دوری نے جعفر بن عون سے، انہوں نے ابو العمیس سے، انہوں نے قاسم بن عبدالرحمن سے نقل کیا: فرات چڑھا تو ایک اونٹ جیسا انار لایا، لوگوں میں چرچا ہوا کہ وہ جنت کا ہے۔ ' + N,[4]))
part('وفات',
 P('ان کی وفات 150 ہجری کے آس پاس ہوئی۔ ان کی حدیث ’’جزء جابری‘‘ میں بلند سند کے ساتھ آئی ہے۔',[5,6]))
out=[{'replace':531,'ur':'ابو العمیس مسعودی رحمہ اللہ','ar':'أبو العميس المسعودي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (7/16–17)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/481_abu_umays.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
