#!/usr/bin/env python3
"""Writes tools/salaf/bio/466_ibn_awn_hilali.json (Siyar row 1258)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1258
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
 P('عبداللہ بن عون ہلالی، ابو محمد بغدادی، ادمی، خراز، امیر (والیِ مصر) ابو عون عبدالملک بن یزید کے بیٹے اور محرز بن عون کے بھائی رحمہ اللہ۔ امام ذہبی نے انہیں امام، محدث، زاہد، عابد اور «برکۃ الوقت» (اپنے زمانے کی برکت) لکھا ہے۔ ان کی ولادت منصور کی خلافت میں ہوئی۔',[0]),
 P('انہوں نے مالک، شریک، یوسف بن یعقوب ماجشون، اسماعیل بن جعفر، اسماعیل بن عیاش، ابراہیم بن سعد، عبدالعزیز بن ابی حازم، عباد بن عباد، عبدالرحمن بن زید اور بہت سے لوگوں سے سنا۔',[1]),
 P('ان سے صحیح مسلم میں امام مسلم نے روایت کی، اور ابو زرعہ، عباس دوری، ابن ابی الدنیا، معمری، موسیٰ بن ہارون، مطین، ابو بکر احمد بن علی مروزی، ابو یعلیٰ، حسن بن سفیان، عبداللہ بن احمد، ابو القاسم بغوی اور بہت سے لوگوں نے بھی روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل کے سامنے ان کا ذکر ہوا تو کہا: ان میں کوئی حرج نہیں، میں انہیں پرانے زمانے سے جانتا ہوں، اور وہ ان کے بارے میں اچھی بات کہتے رہے۔',[3]),
 P('ابن معین، ابو زرعہ، صالح جزرہ اور دارقطنی نے کہا: ثقہ ہیں؛ صالح نے اضافہ کیا: مامون ہیں۔',[4,5]),
 P('بغوی نے کہا: ہمیں عبداللہ بن عون خراز نے بیان کیا، اور وہ اللہ کے بہترین بندوں میں سے تھے؛ اور ایک بار کہا: وہ ابدال میں سے تھے۔ کہا جاتا ہے کہ وہ ابدال میں سے ہیں۔',[6,7]))
part('وفات',
 P('ان کی وفات رمضان کے پانچ دن گزرنے پر 232 ہجری میں ہوئی؛ موسیٰ بن ہارون نے اضافہ کیا: پیر کے دن، بغداد میں۔',[8,9]))
out=[{'replace':517,'ur':'عبداللہ بن عون ہلالی رحمہ اللہ','ar':'عبد الله بن عون الهلالي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/375–376)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/466_ibn_awn_hilali.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
