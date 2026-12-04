#!/usr/bin/env python3
"""Writes tools/salaf/bio/167_anas_sirin.json (Siyar row 885)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=885
S=segs(row(R));PG=locate(S,25)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 4/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
part('شخصیت کا خلاصہ',
 P('شہرت: انس بن سیرین انصاری بصری رحمہ اللہ، سیدنا انس بن مالک رضی اللہ عنہ کے آزاد کردہ غلام؛ علامت (ع)، یعنی چھ کتابوں میں ان کی روایت ہے۔ امام ذہبی نے لکھا: وہ ابن سیرین کے بھائیوں میں سب سے آخر میں فوت ہوئے، اور انہیں سیدنا زید بن ثابت رضی اللہ عنہ کے پاس لے جایا گیا تھا۔',[0]),
 PT('تاریخ الاسلام میں امام ذہبی نے لکھا: وہ انصاری آزاد کردہ غلام، بصری، سیرین کی اولاد میں سب سے آخر میں فوت ہونے والے تھے؛ ان کی پیدائش سیدنا عثمان رضی اللہ عنہ کی خلافت کے آخر میں ہوئی۔',7,'322–325'))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے جندب بجلی، سیدنا ابن عمر، سیدنا ابن عباس رضی اللہ عنہم اور مسروق سے روایت کی۔',[1]),
 P('ان سے ابن عون، خالد، شعبہ، دونوں حماد، ہمام، ابان عطار اور بہت سے لوگوں نے روایت کی۔',[2]),
 PT('تاریخ الاسلام میں خالد سے مراد خالد حذاء ہیں، اور جندب کو جندب بن عبد اللہ لکھا ہے۔',7,'322–325'))
part('علماء کے اقوال',
 P('امام ذہبی نے لکھا: یحییٰ بن معین اور دوسروں نے ان کی توثیق کی۔',[3]),
 PT('تاریخ الاسلام میں بھی ہے: ابن معین وغیرہ نے ان کی توثیق کی۔',7,'322–325'))
part('وفات',
 P('امام ذہبی نے لکھا: وہ 120 ہجری میں فوت ہوئے، اور کہا جاتا ہے کہ 118 ہجری میں، «واللہ اعلم»۔',[4,5]),
 PT('تاریخ الاسلام میں انہوں نے لکھا: صحیح قول کے مطابق 120 ہجری، اور کہا جاتا ہے 118 ہجری۔',7,'322–325'))
out=[{'replace':217,'ur':'انس بن سیرین رحمہ اللہ','ar':'أنس بن سيرين رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'upto':6,'label':'مصدر: سیر اعلام النبلاء (4/622–623)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/167_anas_sirin.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
