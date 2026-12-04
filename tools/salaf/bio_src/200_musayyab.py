#!/usr/bin/env python3
"""Writes tools/salaf/bio/200_musayyab.json (Siyar row 921)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=921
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
 P('شہرت: مسیّب بن رافع اسدی رحمہ اللہ، ابو العلاء، کاہلی، کوفی۔',[0]),
 P('امام ذہبی نے انہیں فقیہ کبیر اور ثبت (مضبوط راوی) لکھا۔',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا جابر بن سمرہ، سیدنا ابو سعید خدری، سیدنا براء بن عازب رضی اللہ عنہم اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے ان کے بیٹے علاء، اعمش، منصور، ابو اسحاق اور دوسرے لوگوں نے روایت کی۔',[2]),
 P('امام یحییٰ بن معین نے کہا: انہوں نے صحابہ میں سے صرف سیدنا براء اور سیدنا عامر بن عبدہ رضی اللہ عنہما سے سماع کیا ہے۔',[3]))
part('قضا سے انکار',
 P('کہا گیا ہے کہ امیر عمر بن ہبیرہ نے مسیّب کو قاضی بنانا چاہا تو انہوں نے کہا: مجھے یہ خوش نہیں کرتا، چاہے آپ کی مسجد کے ستون میرے لیے سونے کے ہو جائیں۔ ('+N+')',[4]),
 PS('ابن سعد نے اسحاق بن یحییٰ بن طلحہ کے واسطے سے یہی واقعہ نقل کیا: عمر بن ہبیرہ نے انہیں قضا سونپنے کے لیے بلایا تو انہوں نے یہی جواب دیا۔ ('+N+')',8,'410–411'))
part('وفات',
 P('کہا گیا ہے کہ مسیّب بن رافع 105 ہجری میں فوت ہوئے۔',[5]),
 PS('ابن سعد نے بھی ان کی وفات 105 ہجری لکھی۔',8,'410–411'))
out=[{'replace':250,'ur':'مسیّب بن رافع اسدی رحمہ اللہ','ar':'المسيب بن رافع الأسدي رحمه الله (ت ١٠٥هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/102–103)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/200_musayyab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
