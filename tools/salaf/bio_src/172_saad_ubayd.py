#!/usr/bin/env python3
"""Writes tools/salaf/bio/172_saad_ubayd.json (Siyar row 890)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=890
S=segs(row(R));PG=locate(S,25)
def fn(sg):
    return '{{سیر اعلام النبلاء، امام ذہبی، 5/9}}'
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
 P('شہرت: سعد بن عبید ابو حمزہ سلمی کوفی رحمہ اللہ؛ علامت (ع)، یعنی چھ کتابوں میں ان کی روایت ہے۔ امام ذہبی نے لکھا: وہ امام، ثقہ اور کوفہ کے علماء میں سے تھے، اور ابو عبد الرحمن سلمی رحمہ اللہ کی بیٹی کے شوہر تھے۔',[0]))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے سیدنا ابن عمر، سیدنا براء بن عازب اور سیدنا مستورد بن احنف رضی اللہ عنہم سے روایت کی۔',[1]),
 P('ان سے زبید یامی، اسماعیل سدی، منصور، اعمش اور فطر بن خلیفہ نے روایت کی۔',[2]))
part('علماء کے اقوال',
 P('امام ذہبی نے لکھا: امام نسائی اور دوسرے علماء نے ان کی توثیق کی۔',[4]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ سو ہجری کے بعد فوت ہوئے۔ پھر لکھا: وہ ادھیڑ عمر میں، تقریباً سو ہجری کے کچھ اوپر کے سالوں میں فوت ہوئے، اور اگر ان کی وفات اتنی پہلے نہ ہوتی تو میں انہیں اگلے طبقے میں شمار کرتا - واللہ اعلم۔ ہم نے کوئی سال متعین نہیں کیا۔',[3,5]))
part('ایک وضاحت',
 'امام ابن سعد کی «الطبقات الکبریٰ» میں ایک ترجمہ «سعد بن عبید انصاری» (سیدنا سعد القاری رضی اللہ عنہ، جو قادسیہ میں شہید ہوئے) کا ہے؛ وہ اس تابعی کے علاوہ ایک اور شخص ہیں اور یہاں شامل نہیں کیے گئے۔ ایک اور مختصر ترجمہ «سعد بن عبیدہ سلمی» کے نام سے ہے؛ ہم اسے اسی شخص کا ترجمہ قرار نہیں دیتے، اس لیے یہاں نہیں لیا۔')
out=[{'replace':222,'ur':'سعد بن عبید ابو حمزہ سلمی رحمہ اللہ','ar':'سعد بن عبيد أبو حمزة السلمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/9)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/172_saad_ubayd.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
