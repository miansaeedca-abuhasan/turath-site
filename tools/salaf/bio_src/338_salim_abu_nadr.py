#!/usr/bin/env python3
"""Writes tools/salaf/bio/338_salim_abu_nadr.json (Siyar row 1097)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1102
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
part('شخصیت کا خلاصہ',
 P('سالم ابو النضر بن ابی امیہ مدنی رحمہ اللہ، عمر بن عبیداللہ تیمی کے کاتب اور آزاد کردہ غلام۔ ان کے نام کے ساتھ ’’ع‘‘ کی علامت ہے، یعنی چھے کتب کے مؤلفین نے ان سے روایت لی۔',[0]),
 PS('ابن سعد نے انہیں عمر بن عبیداللہ بن معمر تیمی (قریش کی شاخ تیم) کا مولیٰ لکھا ہے۔',7,'506'))
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا انس بن مالک رضی اللہ عنہ، عبید بن حنین، بسر بن سعید، سلیمان بن یسار، عمیر مولیٰ ابن عباس اور عامر بن سعد سے روایت کی۔ سیدنا عبداللہ بن ابی اوفیٰ رضی اللہ عنہ نے انہیں (خط میں) وہ حدیث لکھ کر بھیجی جو صحیحین میں ہے: ’’دشمن سے ملاقات کی تمنا نہ کرو۔‘‘',[1]),
 PS('ابن سعد نے ان کے اساتذہ میں مالک بن ابی عامر، ابو مرہ مولیٰ ام ہانی، بسر بن سعید اور ابو سلمہ بن عبدالرحمن کا ذکر کیا ہے۔',7,'506'),
 P('ان سے موسیٰ بن عقبہ، عمرو بن حارث، مالک، لیث بن سعد، دونوں سفیان (ثوری اور ابن عیینہ)، فلیح بن سلیمان اور دوسروں نے روایت کی۔',[2]))
part('علماء کے اقوال',
 P('علی بن مدینی نے کہا: ان کی تقریباً پچاس احادیث ہیں۔',[3]),
 P('ابو حاتم نے کہا: صالح، ثقہ۔',[4]),
 PS('ابن سعد نے کہا: وہ ثقہ اور کثیر الحدیث تھے۔',7,'506'))
part('وفات',
 P('امام ذہبی نے ایک قول لکھا کہ سالم ابو النضر 129 ہجری میں فوت ہوئے، اور ابو عبید قاسم بن سلام نے 133 ہجری لکھا۔',[5,6]),
 PS('ابن سعد نے لکھا ہے کہ وہ مروان بن محمد کی خلافت میں فوت ہوئے۔ ہم ان میں سے کسی قول کو ترجیح نہیں دیتے۔',7,'506'))
out=[{'replace':388,'ur':'سالم ابو النضر مدنی رحمہ اللہ','ar':'سالم أبو النضر المدني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/6)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/338_salim_abu_nadr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
