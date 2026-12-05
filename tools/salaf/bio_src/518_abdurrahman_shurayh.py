#!/usr/bin/env python3
"""Writes tools/salaf/bio/518_abdurrahman_shurayh.json (Siyar row 1334)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1334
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
 P('عبدالرحمن بن شریح ابو شریح معافری رحمہ اللہ۔ امام ذہبی نے انہیں امام، قدوہ، ربانی اور عابد لکھا ہے؛ وہ معافری اور اسکندرانی (اسکندریہ کے) ہیں، اور ان کی روایات کتب ستہ میں ہیں۔',[0]),
 P('انہوں نے ابو قبیل معافری، موسیٰ بن وردان، ابو ہانی حمید بن ہانی، ابو زبیر مکی اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے ابن مبارک، ابن وہب، مقری، عبداللہ بن صالح، ہانی بن متوکل اور دوسرے لوگوں نے روایت کی۔',[2]),
 P('امام ذہبی نے کہا: وہ اللہ کی طرف متوجہ، زاہد اور اپنے کام میں لگے رہنے والے تھے۔ یحییٰ بن معین نے انہیں ثقہ کہا اور ابو حاتم نے کہا: ان میں کوئی حرج نہیں۔',[3,4,5]))
part('ان کی نصیحت',
 P('ہانی بن متوکل نے محمد بن عبادہ معافری سے روایت کیا: ہم ابو شریح رحمہ اللہ کے پاس تھے تو مسائل بہت ہو گئے، انہوں نے فرمایا: تمہارے دل میلے ہو گئے ہیں، خالد بن حمید مہری کے پاس جاؤ، اپنے دلوں کو ہلکا کرو اور یہ رغبت دلانے والی اور دل نرم کرنے والی باتیں سیکھو، کیونکہ یہ عبادت کو تازہ کرتی ہیں، زہد پیدا کرتی ہیں اور محبت کھینچ لاتی ہیں؛ اور مسائل کم پوچھو، کیونکہ جو واقعہ پیش نہ آیا ہو اس کے بارے میں مسائل دل کو سخت کرتے ہیں اور دشمنی پیدا کرتے ہیں۔ ' + N,[6]),
 P('امام ذہبی نے اس پر لکھا: اللہ کی قسم، انہوں نے سچ کہا۔ پھر اس کا کیا حال ہو جب اصول کے مسائل ہوں، اور کلام کے لوازم نص کے مقابلے میں ہوں؟ اور کیا حال ہو جب وہ منطق کے شبہات، حکمت کے قواعد اور پہلوں کے دین سے ہوں؟ اللہ ہی کی پناہ؛ میں اللہ پر ایمان لایا اور قوت صرف اللہ ہی سے ہے۔',[7]))
part('وفات',
 P('ابو شریح شعبان 167 ہجری میں فوت ہوئے۔ ان کی عمر ستر کے قریب تھی اور وہ عمل کرنے والے علماء میں سے تھے۔ امام ذہبی نے لکھا: وہ حیوہ بن شریح کے بھائی نہیں، صرف تقویٰ اور علم میں ان کے بھائی ہیں۔',[8,9]))
out=[{'replace':568,'ur':'عبدالرحمن بن شریح معافری رحمہ اللہ','ar':'عبد الرحمن بن شريح المعافري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/518_abdurrahman_shurayh.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
