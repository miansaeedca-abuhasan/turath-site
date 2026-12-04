#!/usr/bin/env python3
"""Writes tools/salaf/bio/190_abu_safar.json (Siyar row 909)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=911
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
 P('شہرت: ابو السفر سعید بن یحمد ہمدانی رحمہ اللہ، کوفی اور فقیہ۔',[0]),
 PS('امام ابن سعد نے لکھا: ابو السفر سعید بن یحمد ثوری تھے، قبیلہ ہمدان سے۔ وہ ثقہ اور کم حدیث بیان کرنے والے تھے۔',8,'416'),
 P('امام یحییٰ بن معین اور دوسرے ائمہ نے انہیں ثقہ قرار دیا۔',[3]))
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا ابن عباس، سیدنا براء بن عازب، سیدنا عبد اللہ بن عمرو، سیدنا ابن عمر رضی اللہ عنہم اور ناجیہ بن کعب سے روایت کی۔',[1]),
 P('ان سے اعمش، اسماعیل بن ابی خالد، یونس بن ابی اسحاق، مالک بن مغول اور دوسرے لوگوں نے روایت کی۔',[2]))
part('وفات',
 P('امام ذہبی نے «سیر» میں ان کی وفات 113 ہجری لکھی۔',[4]),
 PS('امام ابن سعد نے لکھا: وہ خالد بن عبد اللہ قسری کی کوفہ پر گورنری کے دوران فوت ہوئے۔',8,'416'),
 PT('امام ذہبی نے «تاریخ الاسلام» میں 113 ہجری کی وفات پانے والوں میں «ابو السفر سعید بن محمد» لکھا؛ یہاں نام کی صورت «محمد» چھپی ہوئی ہے، جبکہ «سیر» اور ابن سعد میں «یحمد» ہے۔ ہم نے ان دونوں صورتوں میں سے کسی کو ترجیح نہیں دی۔',7,'307–309'))
out=[{'replace':240,'ur':'ابو السفر سعید بن یُحمِد ہمدانی رحمہ اللہ','ar':'أبو السفر سعيد بن يحمد الهمداني رحمه الله (ت ١١٣هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/70)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/190_abu_safar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
