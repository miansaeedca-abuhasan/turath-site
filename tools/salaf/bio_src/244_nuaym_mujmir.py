#!/usr/bin/env python3
"""Writes tools/salaf/bio/244_nuaym_mujmir.json (Siyar row 979)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=979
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
 P('نعیم بن عبداللہ مجمر مدنی فقیہ تھے، آل عمر بن خطاب رضی اللہ عنہ کے مولیٰ تھے۔ وہ مسجد نبوی صلی اللہ علیہ وسلم میں بخور (دھونی) دیا کرتے تھے، اسی لیے "مجمر" کہلائے۔',[0]),
 P('امام ذہبی نے انہیں علماء کی باقی ماندہ شخصیات میں سے لکھا ہے۔',[3])),
part('اساتذہ اور شاگرد',
 P('وہ ایک مدت تک ابو ہریرہ رضی اللہ عنہ کی مجلس میں بیٹھے، اور ابن عمر، جابر رضی اللہ عنہم اور ایک جماعت سے بھی سنا۔ امام مالک ان سے نقل کرتے ہیں کہ انہوں نے کہا: میں بیس سال ابو ہریرہ رضی اللہ عنہ کی مجلس میں بیٹھا۔',[1,2,6]),
 P('ان سے علاء بن عبدالرحمٰن، سعید بن ابی ہلال، امام مالک بن انس، فلیح بن سلیمان، ہشام بن سعد، مسلم بن خالد اور دوسرے حضرات نے روایت کی۔',[5])),
part('علماء کی رائے اور وفات',
 P('ابو حاتم اور دوسرے ائمہ نے انہیں ثقہ قرار دیا۔',[4]),
 P('امام ذہبی کہتے ہیں: وہ تقریباً 120 ہجری کے قریب تک زندہ رہے۔ یہ امام ذہبی کا اپنا اندازہ ہے، کسی ایک سال کی صراحت نہیں۔',[7]))

out=[{'replace':294,'ur':'نعیم بن عبداللہ مجمر رحمہ اللہ','ar':'نعيم بن عبد الله المجمر رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/227)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/244_nuaym_mujmir.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
