#!/usr/bin/env python3
"""Writes tools/salaf/bio/427_burayd_abdullah.json (Siyar row 1214)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1214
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
 P('برید بن عبداللہ بن ابی بردہ اشعری کوفی، ابو بردہ رحمہ اللہ، ابو موسیٰ اشعری رضی اللہ عنہ کے پڑپوتے، محدث۔ انہوں نے اپنے دادا سے، حسن اور عطاء بن ابی رباح سے روایت کی، اور ان سے دونوں سفیان، ابن مبارک، ابو معاویہ، حفص بن غیاث، ابو نعیم، ابو اسامہ اور بہت سے لوگوں نے روایت کی۔ امام ذہبی نے کہا: وہ صدوق ہیں اور صحیحین میں ان سے حجت پکڑی گئی۔',[0,1,2,3,4]))
part('ائمہ کے اقوال',
 P('ابو حاتم نے کہا: ان سے حجت نہیں پکڑی جاتی، اور یہ بھی کہا: مضبوط نہیں، ان کی حدیث لکھی جاتی ہے۔ نسائی نے کہا: قوی نہیں۔ فلاس نے کہا: میں نے یحییٰ اور عبدالرحمن (بن مہدی) کو ان سے کچھ بھی روایت کرتے نہیں سنا۔ ابن معین، عجلی اور دیگر نے کہا: ثقہ ہیں۔',[5,6,7,8,9]),
 P('احمد بن حنبل نے کہا: منکر روایات بیان کرتے ہیں، طلحہ بن یحییٰ مجھے ان سے زیادہ پسند ہیں۔ ابن عدی نے کہا: مجھے ان کی حدیث میں کوئی ایسی چیز نہیں ملی جسے میں منکر کہوں، سوائے اس حدیث کے کہ «جب اللہ کسی امت کے ساتھ بھلائی کا ارادہ کرتا ہے تو اس کے نبی کو قبض کر لیتا ہے» (اس کی طرف ابن عدی نے اشارہ کیا ہے)۔ ان سے ابو اسامہ نے سب سے زیادہ روایت کی، اور ان سے ان کی احادیث درست ہیں، اور مجھے امید ہے کہ ان میں کوئی حرج نہیں۔',[10,11,12]))
part('وفات',
 P('امام ذہبی نے کہا: ان کی وفات 140 ہجری کے کچھ اوپر سالوں میں ہوئی (نیف و اربعین و مائۃ)۔ ان کی کئی احادیث صحاح میں ہیں۔',[13,14]))
out=[{'replace':477,'ur':'برید بن عبداللہ بن ابی بردہ رحمہ اللہ','ar':'بريد بن عبد الله بن أبي بردة رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/251–252)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/427_burayd_abdullah.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
