#!/usr/bin/env python3
"""Writes tools/salaf/bio/391_abu_hashim_rummani.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1167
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
 P('ابو ہاشم رمانی واسطی رحمہ اللہ، امام ذہبی کے الفاظ میں ثقہ اور حجت۔ ان کی روایت صحاح ستہ میں ہے۔ ان کا نام یحییٰ بن دینار بتایا گیا ہے، اور ایک قول ہے کہ نافع۔ ہم ان میں سے کسی ایک قول کو ترجیح نہیں دیتے۔',[0,1,2]),
 P('انہوں نے ابو العالیہ، عبدالرحمن بن ابی لیلیٰ، سعید بن جبیر، ابو عمر زاذان، ابو وائل، ابو الاحوص، ابو مجلز، ابراہیم نخعی، مجاہد، عکرمہ، ابو صالح اور دیگر سے روایت کی۔ ان سے خلف بن خلیفہ، ہشیم، روح بن قاسم، شریک، شعبہ، سفیان، قیس بن ربیع اور دیگر نے روایت کی۔',[3,4]),
 P('امام ذہبی نے لکھا کہ صحاح ستہ میں ان سے دلیل لی گئی ہے اور وہ ان لوگوں میں سے ہیں جن کی حدیث جمع کی جاتی ہے۔',[5]))
part('وفات',
 P('ان کی وفات 132 ہجری میں ہوئی۔',[6]))
out=[{'replace':441,'ur':'ابو ہاشم رمانی رحمہ اللہ','ar':'أبو هاشم الرماني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/152)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/391_abu_hashim_rummani.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
