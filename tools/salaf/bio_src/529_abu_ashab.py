#!/usr/bin/env python3
"""Writes tools/salaf/bio/529_abu_ashab.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1357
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
 P('ابو الاشہب جعفر بن حیان عطاردی، بصری، خراز (چمڑے کے کام والے)، نابینا؛ امام ذہبی رحمہ اللہ نے انہیں امام اور حجت لکھا ہے اور «بقایا مشیخہ» (پرانے مشائخ کی نشانی) میں شمار کیا ہے۔',[0]),
 P('کہا گیا کہ ان کی پیدائش 70 ہجری میں ہوئی؛ اس حساب سے انہوں نے انس بن مالک رضی اللہ عنہ کے زمانے کے کچھ سال پائے جو بصرہ میں تھے۔ امام ذہبی نے تعجب سے لکھا کہ پھر انہوں نے ان سے سنا کیوں نہیں، حالانکہ انہوں نے طاؤس کو احرام کی حالت میں دیکھا تھا۔ ابو عمرو دانی نے نقل کیا کہ انہوں نے ابو رجاء عطاردی پر قرآن پڑھا۔',[5]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو جوزاء ربعی، حسن بصری، بکر بن عبداللہ مزنی، ابو رجاء عطاردی، ابو نضرہ عبدی، عبدالرحمن بن طرفہ، محمد بن واسع اور ایک جماعت سے حدیث بیان کی۔',[1]),
 P('ان سے بہت سے لوگوں نے روایت کی، جن میں ابن مبارک، یحییٰ قطان، ابو الولید، عاصم بن علی، ابو نصر تمار، علی بن جعد، ابو سلمہ منقری اور شیبان بن فروخ شامل ہیں۔',[2]),
 P('حماد بن زید نے کہا کہ وہ ابو جوزاء سے نہیں ملے (امام ذہبی نے اس پر «کذا قال» لکھا، یعنی انہوں نے ایسا کہا)۔',[6]))
part('اہل علم کے اقوال',
 P('یحییٰ بن معین، ابو حاتم اور دوسروں نے انہیں ثقہ قرار دیا۔ امام ذہبی نے لکھا کہ وہ ثقاہت اور سچائی میں جریر بن حازم کے درجے کے ہیں۔',[3,4]))
part('وفات',
 P('امام ذہبی نے لکھا کہ وہ شعبان کے آخر میں 165 ہجری میں فوت ہوئے، اور جس نے 162 ہجری کہا اس نے وہم کیا۔',[7,8]))
out=[{'replace':579,'ur':'ابو الاشہب جعفر بن حیان عطاردی رحمہ اللہ','ar':'أبو الأشهب جعفر بن حيان العطاردي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/529_abu_ashab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
