#!/usr/bin/env python3
"""Writes tools/salaf/bio/191_abu_duha.json (Siyar row 909)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=912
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
 P('شہرت: ابو الضحیٰ مسلم بن صبیح قرشی رحمہ اللہ، کوفی؛ آل سعید بن عاص کے مولیٰ۔',[0]),
 PT('امام ذہبی نے «تاریخ الاسلام» میں انہیں کوفی عطار اور ہمدان کا مولیٰ لکھا۔',6,'525–528'),
 P('وہ فقہ اور تفسیر کے ائمہ میں سے تھے، ثقہ اور حجت تھے، اور عطر فروش تھے۔',[4]),
 PT('امام ابو زرعہ اور دوسرے ائمہ نے انہیں ثقہ قرار دیا۔',6,'525–528'))
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا ابن عباس، سیدنا ابن عمر، سیدنا نعمان بن بشیر رضی اللہ عنہم اور مسروق وغیرہ سے سنا۔',[1]),
 PT('«تاریخ الاسلام» میں ان کے اساتذہ میں سیدنا جریر بن عبد اللہ رضی اللہ عنہ اور علقمہ کا نام بھی آیا ہے۔',6,'525–528'),
 P('انہوں نے علقمہ وغیرہ سے فقہ حاصل کی۔',[3]),
 P('ان سے مغیرہ، منصور، اعمش، فطر بن خلیفہ اور دوسرے لوگوں نے روایت کی۔',[2]),
 PT('«تاریخ الاسلام» میں ان کے شاگردوں میں ابو یعفور عبد الرحمن بن عبید اور عباد بن منصور کا نام بھی آیا ہے۔',6,'525–528'))
part('وفات',
 P('امام ذہبی نے «سیر» میں لکھا: ان کی وفات تقریباً سن 100 ہجری میں، امیر المؤمنین عمر بن عبد العزیز رحمہ اللہ کی خلافت کے دوران ہوئی۔',[5]),
 PT('«تاریخ الاسلام» میں خلیفہ بن خیاط سے نقل ہے: وہ عمر بن عبد العزیز رحمہ اللہ کی خلافت میں فوت ہوئے۔',6,'525–528'))
out=[{'replace':241,'ur':'ابو الضحیٰ مسلم بن صُبَیح رحمہ اللہ','ar':'أبو الضحى مسلم بن صبيح رحمه الله (ت ١٠٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/71)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/191_abu_duha.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
