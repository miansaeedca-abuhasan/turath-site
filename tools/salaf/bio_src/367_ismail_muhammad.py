#!/usr/bin/env python3
"""Writes tools/salaf/bio/367_ismail_muhammad.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1141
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
 P('اسماعیل بن محمد بن سعد بن ابی وقاص زہری رحمہ اللہ (صحابی رسول سعد بن ابی وقاص رضی اللہ عنہ کے پوتے)۔ امام ذہبی نے انہیں امام اور ثبت (پختہ) لکھا ہے، کنیت ابو محمد مدنی۔ وہ صغار تابعین میں شمار ہوتے ہیں۔',[0,1]),
 P('انہوں نے اپنے والد، اپنے دونوں چچاؤں عامر اور مصعب، انس بن مالک اور ایک جماعت سے روایت کی۔ ان سے صالح بن کیسان، مالک، سفیان بن عیینہ اور ایک جماعت نے روایت کی۔',[2,3]))
part('اہل علم کی رائے',
 P('یحییٰ بن معین نے کہا: ثقہ، حجت۔ ابن عیینہ نے کہا: وہ ان لوگوں میں سب سے بلند مرتبے والوں میں سے تھے۔ یعقوب بن شیبہ نے کہا: وہ مدینہ کے فقہاء میں سے تھے۔',[4,5,6]))
part('حجاج کے ہاتھوں آزمائش',
 P('امام ذہبی نے لکھا: حجاج نے ان کے والد محمد کو قتل کیا کیونکہ وہ ابن اشعث کے ساتھ کھڑے ہوئے تھے، اور یہ (اسماعیل) قید کر لیے گئے۔ حجاج نے انہیں عبدالملک بن مروان کے پاس بھیجا تو اس نے انہیں معاف کر دیا، کیونکہ وہ ابھی بالغ نہیں ہوئے تھے۔',[7]))
part('وفات',
 P('ان کی وفات 134 ہجری میں ہوئی۔',[8]))
out=[{'replace':417,'ur':'اسماعیل بن محمد بن سعد بن ابی وقاص رحمہ اللہ','ar':'إسماعيل بن محمد بن سعد بن أبي وقاص رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/128–129)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/367_ismail_muhammad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
