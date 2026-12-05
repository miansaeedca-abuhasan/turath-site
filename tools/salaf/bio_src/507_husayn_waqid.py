#!/usr/bin/env python3
"""Writes tools/salaf/bio/507_husayn_waqid.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1315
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
 P('حسین بن واقد ابو عبداللہ قرشی مروزی رحمہ اللہ، امیر عبداللہ بن عامر بن کریز کے آزاد کردہ غلام۔ امام ذہبی نے انہیں امام کبیر، مرو کے قاضی اور مرو کے شیخ لکھا ہے۔',[0]),
 P('انہوں نے عکرمہ، ابن بریدہ، یزید نحوی، محمد بن زیاد، عبدالملک بن عمیر اور ایک جماعت سے روایت کی؛ ان سے ان کے بیٹے علی بن حسین، فضل سینانی، زید بن حباب، علی بن حسن بن شقیق اور دوسروں نے روایت کی۔',[1, 2]))
part('اقوال اور حالات',
 P('نسائی نے کہا: ان میں کوئی حرج نہیں۔ ابن معین نے کہا: ثقہ۔ احمد نے کہا: ان کی بعض حدیث میں نکارت ہے۔ ایک قول ہے کہ وہ بازار سے ضرورت کا سامان خود اٹھا کر لاتے تھے، اور مرو میں ان کی بڑی شان اور فضیلت تھی۔ ان سے منقول ہے: میں نے اعمش کے سامنے قراءت کی تو انہوں نے مجھ سے کہا: مجھ پر کسی نے تم سے بہتر قراءت نہیں کی۔',[3, 4, 5, 6, 7]),
 P('امام ذہبی نے ان کی منکر روایات کے طور پر دو حدیثیں ذکر کیں: ایک: ’’میری خواہش ہے کہ ہمارے پاس سرخ گندم کی سفید روٹی ہو جس پر گھی اور دودھ لگا ہو‘‘؛ اور دوسری ابو زبیر عن جابر مرفوعاً: ’’مجھے دنیا کی کنجیاں ایک چتکبرے گھوڑے پر دی گئیں جس پر ریشم کی چادر تھی‘‘۔ امام ذہبی نے پہلی کے بارے میں لکھا کہ یہ امام مسلم کی شرط پر ہے۔',[7, 8, 9]))
part('وفات',
 P('ان کی وفات 157 ہجری میں ہوئی، اور ایک قول ہے: 159 ہجری میں۔',[10, 11]))
out=[{'replace':557,'ur':'حسین بن واقد مروزی رحمہ اللہ','ar':'حسين بن واقد المروزي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/507_husayn_waqid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
