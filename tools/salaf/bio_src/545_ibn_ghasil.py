#!/usr/bin/env python3
"""Writes tools/salaf/bio/545_ibn_ghasil.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1382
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
 P('ابن غسیل انصاری عبدالرحمن بن سلیمان، صحابی رسول سیدنا عبداللہ بن حنظلہ بن راہب انصاری اوسی رضی اللہ عنہ کے بیٹے، مدنی، فقیہ، محدث، کنیت ابو سلیمان۔',[0]),
 P('ان کے دادا حنظلہ کو «غسیل» اس لیے کہا گیا کہ جب وہ احد کے دن شہید ہوئے تو حالت جنابت میں تھے اور فرشتوں نے انہیں غسل دیا۔',[1]),
 P('عبدالرحمن نے صحابہ میں سے سیدنا سہل بن سعد ساعدی رضی اللہ عنہ کو دیکھا۔ انہوں نے عکرمہ، اسید بن علی بن عبید، منذر بن ابی اسید ساعدی، ان کے بھائی زبیر، عباس بن سہل، عاصم بن عمر بن قتادہ اور دوسروں سے حدیث بیان کی۔',[2,3]),
 P('ان سے وکیع، ابو احمد زبیری، ابو نعیم، ابو الولید طیالسی، یحییٰ بن عبدالحمید حمانی، احمد بن یعقوب مسعودی، ابراہیم بن ابی وزیر، محمد بن عبدالواہب، جبارہ بن مغلس اور کئی دوسروں نے روایت کی۔',[4]))
part('اہل علم کے اقوال',
 P('ابو زرعہ اور دارقطنی نے انہیں ثقہ کہا۔ نسائی نے کہا: قوی نہیں ہیں۔ عثمان دارمی نے یحییٰ (بن معین) سے نقل کیا: «صویلح» (یعنی کچھ صالح)۔',[5,6,7]))
part('وفات',
 P('ان کی وفات 171 ہجری میں ہوئی، جب کہ ان کی عمر نوے سال سے زیادہ تھی۔',[8]))
out=[{'replace':595,'ur':'ابن غسیل انصاری رحمہ اللہ','ar':'ابن الغسيل الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/545_ibn_ghasil.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
