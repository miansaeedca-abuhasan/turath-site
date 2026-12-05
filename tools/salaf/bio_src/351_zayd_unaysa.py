#!/usr/bin/env python3
"""Writes tools/salaf/bio/351_zayd_unaysa.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1123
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
 P('زید بن ابی انیسہ، ابو اسامہ جزری رہاوی غنوی رحمہ اللہ، آل غنی بن اعصر کے آزاد کردہ غلام تھے۔ امام ذہبی نے انہیں امام، حافظ اور ثبت (پختہ) لکھا ہے۔',[0]),
 P('وہ اپنے زمانے میں جزیرہ (الجزیرہ) کے عالم تھے اور شعبہ اور مالک کے طبقے سے تھے، لیکن ان کی وفات جلد ہو گئی۔ وہ رہا شہر میں رہتے تھے۔',[1,8]))
part('اساتذہ اور شاگرد',
 P('انہوں نے حکم بن عتیبہ، عطاء بن ابی رباح، شہر بن حوشب، طلحہ بن مصرف، عمرو بن مرہ، عدی بن ثابت، سعید مقبری، نعیم مجمر، ابو اسحاق سبیعی اور بہت سے دوسرے لوگوں سے روایت کی۔',[3]),
 P('ان سے ابو حنیفہ، عمرو بن حارث، مالک بن انس، معقل بن عبید اللہ جزری، ابو عبدالرحیم خالد بن یزید، عبید اللہ بن عمرو اور دوسروں نے روایت کی۔',[4]))
part('اہل علم کی رائے',
 P('یحییٰ بن معین اور دوسروں نے انہیں ثقہ کہا۔',[5]),
 P('امام نسائی نے کہا: ان میں کوئی حرج نہیں۔',[6]),
 P('ابن سعد نے کہا: وہ ثقہ، فقیہ، علم کے راوی اور کثیر الحدیث تھے۔',[7]),
 P('امام ذہبی نے لکھا: مجھے ان کی احادیث کا ایک جزء ملا ہے۔',[8]))
part('وفات',
 P('وہ بنو امیہ کے زمانے میں جوانی کی عمر میں فوت ہوئے۔ کہا گیا کہ وہ چالیس سال کی عمر کو نہیں پہنچے۔',[2,9]),
 P('واقدی نے کہا: ان کی وفات 125 ہجری میں ہوئی۔ ایک اور قول ہے کہ 124 ہجری میں فوت ہوئے۔ تاریخ بخاری میں ہے کہ وہ 36 سال زندہ رہے۔ ہم ان میں سے کسی ایک قول کو ترجیح نہیں دیتے۔',[10,11,12]))
out=[{'replace':401,'ur':'زید بن ابی انیسہ رحمہ اللہ','ar':'زيد بن أبي أنيسة رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/88–89)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/351_zayd_unaysa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
