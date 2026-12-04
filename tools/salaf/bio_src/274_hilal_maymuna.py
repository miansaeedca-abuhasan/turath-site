#!/usr/bin/env python3
"""Writes tools/salaf/bio/274_hilal_maymuna.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1010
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
 P('ہلال بن ابی میمونہ، جن کے نسب میں «علی» بھی آتا ہے، عامری، مدنی رحمہ اللہ، آلِ عامر بن لؤی کے آزاد کردہ غلام تھے۔ امام ذہبی نے انہیں «ثقہ، مشہور» لکھا ہے، اور ان کے نام کے ساتھ صحاح ستہ کی «ع» کی علامت درج ہے۔',[0])),
part('اساتذہ اور شاگرد',
 P('انہوں نے انس بن مالک رضی اللہ عنہ، ابو سلمہ بن عبد الرحمٰن، عطاء بن یسار اور عبد الرحمٰن بن ابی عمرہ سے روایت کی۔',[1]),
 P('ان سے سعید بن ابی ہلال، مالک بن انس، عبد العزیز بن ماجشون اور فلیح بن سلیمان نے روایت کی۔',[2])),
part('جرح و تعدیل',
 P('نسائی نے کہا: ان میں کوئی حرج نہیں۔ ابو حاتم نے کہا: شیخ ہیں، ان کی حدیث لکھی جائے گی۔',[3,4])),
part('وفات',
 P('امام ذہبی کہتے ہیں: ان کی وفات 120 ہجری سے کچھ اوپر (بیس اور کچھ سال بعد ایک سو) کے سال میں ہوئی۔',[5]))

out=[{'replace':324,'ur':'ہلال بن ابی میمونہ رحمہ اللہ','ar':'هلال بن أبي ميمونة رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/265–266)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/274_hilal_maymuna.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
