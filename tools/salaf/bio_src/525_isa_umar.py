#!/usr/bin/env python3
"""Writes tools/salaf/bio/525_isa_umar.json (Siyar row 1347)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1347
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
 P('عیسیٰ بن عمر ابو عمر ہمدانی رحمہ اللہ۔ امام ذہبی نے انہیں امام، مقری اور عابد لکھا ہے؛ کوفی ہیں اور «ہمدانی» کے نام سے مشہور ہوئے، حالانکہ وہ بنو اسد کے آزاد کردہ غلاموں میں سے ہیں۔ ان کی روایات ترمذی اور نسائی میں ہیں۔',[0]),
 P('انہوں نے قراءت سنا کر طلحہ بن مصرف، عاصم بن بہدلہ اور اعمش سے لی۔ ان کے سامنے کسائی، عبید اللہ بن موسیٰ، عبدالرحمن بن ابی حماد، متّ بن عبدالرحمن اور دوسروں نے تلاوت کی۔',[1,2]),
 P('انہوں نے عطاء بن ابی رباح، حماد فقیہ اور عمرو بن مرہ سے حدیث روایت کی؛ اور ان سے ابن مبارک، وکیع، ابو نعیم، فریابی، خلاد بن یحییٰ اور بہت سے لوگوں نے روایت کی۔',[3,4]))
part('اہل علم کے اقوال',
 P('ابن معین اور دوسروں نے انہیں ثقہ کہا۔ امام ذہبی نے لکھا: وہ اپنے زمانے میں کوفہ کے مقری تھے، حمزہ کے بعد اور انہی کے ساتھ۔ ثوری نے کہا: کوفہ میں ان سے بڑھ کر قراءت جاننے والا کوئی نہیں۔',[5,6,7]))
part('وفات',
 P('مطین نے کہا: وہ 156 ہجری میں فوت ہوئے۔',[8]))
out=[{'replace':575,'ur':'عیسیٰ بن عمر ہمدانی رحمہ اللہ','ar':'عيسى بن عمر الهمداني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/525_isa_umar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
