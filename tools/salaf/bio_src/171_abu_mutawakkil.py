#!/usr/bin/env python3
"""Writes tools/salaf/bio/171_abu_mutawakkil.json (Siyar row 889)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=889
S=segs(row(R));PG=locate(S,25)
def fn(sg):
    return '{{سیر اعلام النبلاء، امام ذہبی، 5/8–9}}'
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
 P('شہرت: ابو متوکل ناجی بصری رحمہ اللہ، نام علی بن داود (امام ذہبی نے «دَاوُدَ» لکھا)؛ علامت (ع)، یعنی چھ کتابوں میں ان کی روایت ہے۔ امام ذہبی نے لکھا: وہ محدث اور امام تھے۔',[0]),
 PT('تاریخ الاسلام میں امام ذہبی نے لکھا: وہ ثقہ، بلند مرتبہ اور بڑے تابعین میں سے تھے۔ ان کا نام وہاں علی بن دؤاد لکھا ہے۔',7,'298–301'))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے ام المومنین سیدہ عائشہ، سیدنا ابو ہریرہ، سیدنا ابن عباس، سیدنا ابو سعید خدری اور سیدنا جابر بن عبد اللہ رضی اللہ عنہم سے روایت کی۔',[1]),
 P('ان سے قتادہ، حمید طویل، خالد حذاء، علی بن علی رفاعی، ابو عقیل بشیر بن عقبہ اور کئی لوگوں نے روایت کی۔',[2]),
 PT('تاریخ الاسلام میں شاگردوں میں اسماعیل بن مسلم عبدی کا نام بھی آیا ہے۔',7,'298–301'),
 PS('امام ابن سعد نے لکھا: ابو متوکل ناجی کا نام علی بن داود ہے۔',9,'224'))
part('علماء کے اقوال',
 P('امام ذہبی نے لکھا: ان کے ثقہ ہونے پر اتفاق ہے۔',[3]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 102 ہجری میں ہوئی۔',[4]),
 PT('تاریخ الاسلام میں بھی یہی ہے: وفات 102 ہجری۔',7,'298–301'))
out=[{'replace':221,'ur':'ابو متوکل ناجی رحمہ اللہ','ar':'أبو المتوكل الناجي رحمه الله (ت ١٠٢هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/8–9)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/171_abu_mutawakkil.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
