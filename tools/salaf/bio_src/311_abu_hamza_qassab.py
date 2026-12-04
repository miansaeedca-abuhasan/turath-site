#!/usr/bin/env python3
"""Writes tools/salaf/bio/311_abu_hamza_qassab.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1061
S=segs(row(R));PG=locate(S,60)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 5/%s}}'%(a if a==b else '%d–%d'%(a,b))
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

part('شخصیت کا خلاصہ',
 P('ابو حمزہ قصاب، عمران بن ابی عطاء واسطی رحمہ اللہ، قلیل الحدیث اور صدوق تھے؛ ان کی ولاء بنو اسد سے تھی۔',[0,2,4])),
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا ابن عباس رضی اللہ عنہما اور محمد ابن حنفیہ سے سنا۔',[1]),
 P('ان سے سفیان، شعبہ، ابو عوانہ، ہشیم اور دوسروں نے روایت کی۔',[3])),
part('ائمہ کے اقوال',
 P('ابو زرعہ اور نسائی نے انہیں «لین» قرار دیا۔',[5]),
 P('صحیح مسلم میں ان کی روایت سے یہ حدیث ہے: «لا اشبع اللہ بطنہ» (اللہ اس کا پیٹ نہ بھرے)۔',[6]))
out=[{'replace':361,'ur':'ابو حمزہ قصاب رحمہ اللہ','ar':'أبو حمزة القصاب رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/387–388)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/311_abu_hamza_qassab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
