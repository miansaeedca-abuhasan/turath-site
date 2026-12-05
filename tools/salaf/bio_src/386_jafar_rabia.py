#!/usr/bin/env python3
"""Writes tools/salaf/bio/386_jafar_rabia.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1162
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
 P('جعفر بن ربیعہ بن شرحبیل بن حسنہ کندی، ابو شرحبیل رحمہ اللہ، فقیہ اور امام، بنو زہرہ بن کلاب کے حلیف۔ وہ مصر میں مقیم رہے یا وہیں پیدا ہوئے۔ ان کی روایت صحاح ستہ میں ہے۔',[0,1]),
 P('ان کے والد ربیعہ نے رسول اللہ صلی اللہ علیہ وسلم کا زمانہ پایا اور آپ کو دیکھا؛ جعفر نے عبداللہ بن حارث بن جزء رضی اللہ عنہ کو دیکھا۔ انہوں نے ابو سلمہ بن عبدالرحمن، ابو الخیر مرثد یزنی، عراک بن مالک، اعرج اور دیگر سے روایت کی۔ ان سے لیث بن سعد، بکر بن مضر، عبداللہ بن لہیعہ اور دیگر نے روایت کی۔',[2,3,4]))
part('اہل علم کی رائے',
 P('ابن سعد اور امام نسائی نے انہیں ثقہ کہا۔',[5]))
part('وفات',
 P('ابن سعد نے کہا: ان کی وفات 132 ہجری میں ہوئی۔ ایک قول ہے کہ 136 ہجری میں ہوئی، اور امام ذہبی نے اسے «الأصح» کہا ہے۔ ایک اور قول 134 ہجری کا ہے، یہ شباب نے کہا۔',[6,7,8,9]))
out=[{'replace':436,'ur':'جعفر بن ربیعہ کندی رحمہ اللہ','ar':'جعفر بن ربيعة الكندي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/149)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/386_jafar_rabia.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
