#!/usr/bin/env python3
"""Writes tools/salaf/bio/387_abu_aswad_muhammad.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1163
S=segs(row(R));PG=locate(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 6/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
 P('ابو الاسود محمد بن عبدالرحمن بن نوفل بن اسود اسدی قرشی رحمہ اللہ، عروہ بن زبیر کے یتیم (جن کی کفالت عروہ نے کی)، امام۔ ان کی روایت صحاح ستہ میں ہے۔',[0]),
 P('ان کے والد نے ان کے بارے میں عروہ کو وصیت کی تھی۔ ان کے دادا نوفل ابتدائی مسلمانوں اور حبشہ کی طرف ہجرت کرنے والوں میں سے تھے اور حبشہ ہی میں فوت ہوئے؛ امام ذہبی کے مطابق اس سے لازم آتا ہے کہ ان کے والد عبدالرحمن صغار صحابہ میں سے ہوں۔',[1]),
 P('وہ مصر آئے اور وہاں عروہ بن زبیر کی «المغازی» ان سے روایت کرتے ہوئے بیان کی۔ انہوں نے علی بن حسین، نعمان بن ابی عیاش، عکرمہ اور دیگر سے روایت کی۔ ان سے حیوہ بن شریح، شعبہ بن حجاج، مالک بن انس، ابن لہیعہ، انس بن عیاض لیثی اور دیگر نے روایت کی۔',[2,3,4]))
part('اہل علم کی رائے',
 P('امام ذہبی نے انہیں ثقہ علماء میں شمار کیا اور لکھا کہ وہ صغار تابعین کے شمار میں ہیں۔',[5,6]))
part('وفات',
 P('ان کی وفات 130 کے بعد کے کسی سال (بضع وثلاثین ومائة) میں ہوئی۔',[7]))
out=[{'replace':437,'ur':'ابو الاسود محمد بن عبدالرحمٰن اسدی رحمہ اللہ','ar':'أبو الأسود محمد بن عبد الرحمن الأسدي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/150)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/387_abu_aswad_muhammad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
