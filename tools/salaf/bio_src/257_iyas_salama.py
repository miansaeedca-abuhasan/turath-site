#!/usr/bin/env python3
"""Writes tools/salaf/bio/257_iyas_salama.json (Siyar row 992)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=992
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
 P('ایاس بن سلمہ بن اکوع اسلمی مدنی مشہور ہیں۔ امام ذہبی کہتے ہیں: مجھے معلوم نہیں کہ انہوں نے اپنے والد کے علاوہ کسی اور سے روایت کی ہو۔ ان کی روایات صحاح ستہ میں ہیں۔',[0])),
part('شاگرد',
 P('ان سے موسیٰ بن عبیدہ، عکرمہ بن عمار، ابن ابی ذئب، ابو العمیس عتبہ بن عبداللہ، یعلیٰ بن حارث محاربی اور ایک جماعت نے روایت کی۔',[1])),
part('علماء کی رائے اور وفات',
 P('یحییٰ بن معین نے انہیں ثقہ قرار دیا۔',[2]),
 P('ان کی وفات 119 ہجری میں ہوئی۔',[3]))

out=[{'replace':307,'ur':'ایاس بن سلمہ بن اکوع رحمہ اللہ','ar':'إياس بن سلمة بن الأكوع رحمه الله (ت ١١٩هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/244)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/257_iyas_salama.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
