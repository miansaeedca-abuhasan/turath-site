#!/usr/bin/env python3
"""Writes tools/salaf/bio/550_ibn_zabr.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1401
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
 P('ابن زبر عبداللہ بن علاء بن زبر ربعی دمشقی؛ امام ذہبی نے انہیں امام، محدث اور دمشق کے رئیس لکھا ہے۔ امام مسلم اور ایک جماعت نے ان کی کنیت ابو زبر لکھی، اور امام بخاری نے کہا کہ ان کی کنیت ابو عبدالرحمن ہے۔',[0,8,9]),
 P('انہوں نے قاسم بن محمد، سالم بن عبداللہ، عمر بن عبدالعزیز، مکحول، بسر بن عبیداللہ، عبداللہ بن عامر مقرئ، نافع عمری، ابو سلام ممطور، زہری، بلال بن سعد اور ایک جماعت سے حدیث بیان کی۔ ان سے ان کے بیٹے ابراہیم، ولید بن مسلم، ابن شابور، زید بن حباب، شبابہ، ابو مسہر، مروان بن محمد، عمرو بن ابی سلمہ، ابو مغیرہ خولانی اور دوسرے لوگوں نے روایت کی۔',[1,2]))
part('اہل علم کے اقوال',
 P('یحییٰ بن معین نے انہیں ثقہ کہا۔ دحیم نے کہا: ثقہ تھے اور شہر کے اشراف میں سے تھے۔ امام احمد بن حنبل نے کہا: «مقارب الحدیث» ہیں۔ ابن سعد نے کہا: ان شاء اللہ ثقہ تھے۔ ابو داود اور دارقطنی نے کہا: ثقہ ہیں۔',[3,4,5,6,7]))
part('وفات',
 P('ان کے بیٹے نے کہا: میرے والد 75 ہجری میں پیدا ہوئے اور 165 ہجری میں فوت ہوئے۔ ایک قول ہے کہ 164 ہجری میں فوت ہوئے۔ ہم ان میں سے کسی کو ترجیح نہیں دیتے۔',[10,11]))
out=[{'replace':600,'ur':'ابن زبر عبداللہ بن علاء دمشقی رحمہ اللہ','ar':'ابن زبر عبد الله بن العلاء الدمشقي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/550_ibn_zabr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
