#!/usr/bin/env python3
"""Writes tools/salaf/bio/428_bahz_hakim.json (Siyar row 1215)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1215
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
 P('بہز بن حکیم بن معاویہ بن حیدہ قشیری، ابو عبدالملک، بصری رحمہ اللہ، امام اور محدث۔ ان کے پاس اپنے والد کے واسطے سے اپنے دادا سے اور زرارہ بن اوفیٰ سے کئی احادیث ہیں۔ ان سے دونوں حماد، یحییٰ قطان، روح، ابو اسامہ، ابو عاصم، انصاری، مکی بن ابراہیم اور کئی لوگوں نے روایت کی۔ خطیب نے کہا: ان سے زہری نے بھی روایت کی۔',[0,1,2,10]))
part('ائمہ کے اقوال',
 P('ابن معین، علی (ابن مدینی)، ابو داؤد اور نسائی نے انہیں ثقہ کہا۔ ابو داؤد نے یہ بھی کہا: وہ میرے نزدیک حجت ہیں۔ بخاری نے کہا: لوگ بہز کے بارے میں اختلاف کرتے ہیں۔ حاکم نے کہا: یہ ایک شاذ نسخہ ہے۔',[3,4,5,6]),
 P('ابن حبان نے کہا: بہت خطا کرتے ہیں، اور وہ ان لوگوں میں سے ہیں جن کے بارے میں میں اللہ سے استخارہ کرتا ہوں۔ احمد بن بشیر نے کہا: میں نے انہیں شطرنج کھیلتے دیکھا۔ ابو حاتم نے کہا: ان سے حجت نہیں پکڑی جاتی۔',[7,8,9]))
part('وفات',
 P('امام ذہبی نے کہا: ان کی وفات 150 ہجری سے پہلے ہوئی۔',[11]))
out=[{'replace':478,'ur':'بہز بن حکیم قشیری رحمہ اللہ','ar':'بهز بن حكيم القشيري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/253)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/428_bahz_hakim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
