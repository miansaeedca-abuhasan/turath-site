#!/usr/bin/env python3
"""Writes tools/salaf/bio/443_aban_taghlib.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1232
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
 P('ابان بن تغلب ربعی، کوفی رحمہ اللہ، امام، مقرئ، ابو سعد؛ اور کہا گیا: ابو امیہ۔ انہوں نے حکم بن عتیبہ، عدی بن ثابت، فضیل بن عمرو فقیمی اور ایک جماعت سے حدیث بیان کی۔ امام ذہبی نے لکھا: وہ حمزہ زیات کے ہم عمروں میں سے ہیں، انہیں تابعین میں شمار نہیں کیا گیا لیکن ان کی وفات جلد ہوئی۔ انہوں نے قراءت طلحہ بن مصرف اور عاصم بن ابی نجود سے لی اور حفظ میں اعمش سے استفادہ کیا۔ ان سے ادریس بن یزید اودی، شعبہ، سفیان بن عیینہ، عبداللہ بن ادریس اودی اور دیگر بہت سے لوگوں نے روایت کی اور ان پر قراءت پڑھی۔',[0,1,2,3,4,5]))
part('ائمہ کے اقوال',
 P('امام ذہبی نے کہا: وہ اپنی ذات میں صدوق اور بڑے عالم ہیں، ان کی بدعت ہلکی ہے (وہ شیعہ کہلاتے ہیں)، وہ بڑے لوگوں سے تعرض نہیں کرتے۔ ان کی احادیث سو کے قریب ہیں، بخاری نے ان سے روایت نہیں لی۔',[1,6]))
part('وفات',
 P('ان کی وفات 141 ہجری میں ہوئی۔',[6]))
out=[{'replace':493,'ur':'ابان بن تغلب ربعی رحمہ اللہ','ar':'أبان بن تغلب الربعي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/308)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/443_aban_taghlib.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
