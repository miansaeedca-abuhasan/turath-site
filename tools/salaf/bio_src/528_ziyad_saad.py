#!/usr/bin/env python3
"""Writes tools/salaf/bio/528_ziyad_saad.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1356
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
 P('زیاد بن سعد، کنیت ابو عبدالرحمن، خراسانی؛ امام ذہبی رحمہ اللہ نے انہیں امام، حافظ اور حجت لکھا ہے۔ وہ مکہ میں مجاور رہے اور ابن جریج کے شریک (ہم مجلس ساتھی) تھے، پھر یمن کے علاقے کی بستی «عک» میں جا بسے۔',[0]),
 P('ان کی روایات کتب ستہ میں موجود ہیں۔',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے عمرو بن دینار، ابن شہاب (زہری)، عمرو بن مسلم جندی اور دیگر سے حدیث بیان کی۔',[1]),
 P('ان سے ان کے ساتھیوں نے روایت کی: ابن جریج، مالک، سفیان بن عیینہ، ابو معاویہ ضریر اور دیگر۔',[2]))
part('اہل علم کے اقوال',
 P('امام نسائی اور دوسرے علماء نے انہیں ثقہ قرار دیا۔ امام نسائی نے کہا: ثقہ ہیں، ثبت ہیں۔',[3,5]),
 P('سفیان بن عیینہ نے کہا: وہ زہری کی حدیث کے عالم تھے۔',[4]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ ادھیڑ عمر میں فوت ہوئے اور ان کی وفات ابن جریج کی وفات کے قریب ہوئی۔ سیر میں ان کی وفات کا کوئی سال نہیں لکھا گیا۔',[6]))
out=[{'replace':578,'ur':'زیاد بن سعد خراسانی رحمہ اللہ','ar':'زياد بن سعد الخراساني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/528_ziyad_saad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
