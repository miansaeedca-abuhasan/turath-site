#!/usr/bin/env python3
"""Writes tools/salaf/bio/213_qays_muslim.json (Siyar row 944)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=944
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
 P('شہرت: قیس بن مسلم جدلی، ابو عمرو، کوفی۔ امام ذہبی نے انہیں یوں بیان کیا: امام، محدث۔ سیر کے متن میں ان کے نام کے ساتھ «ع» کی علامت ہے، یعنی چھ کتابوں میں ان کی روایات ہیں۔',[0]),
 PS('ابن سعد نے انہیں «قیس بن مسلم جدلی، قبیلہ جدیلہ قیس کے فرد» لکھا۔ ان کے شیخ وکیع کی سند سے سفیان ثوری نے ان سے روایت کی۔',8,'434'))
part('اساتذہ اور شاگرد',
 P('انہوں نے طارق بن شہاب، عبد الرحمن بن ابی لیلیٰ اور مجاہد بن جبر سے روایت کی۔',[1]),
 P('ان سے ایوب بن عائذ، ابو حنیفہ، مسعر، شعبہ، ابو العمیس، سفیان ثوری اور دوسروں نے روایت کی۔',[2]))
part('علماء کے اقوال',
 P('احمد بن حنبل اور ان کے علاوہ بعض نے انہیں ثقہ قرار دیا۔ ابو داود نے کہا: وہ مرجئہ کی رائے رکھتے تھے۔',[3,4]),
 PS('ابو نعیم فضل بن دکین نے کہا: قیس بن مسلم کی وفات 120 ہجری میں کوفہ میں ہوئی اور وہ ثقہ، ثبت تھے، ان کی حدیث صالح ہے۔',8,'434'),
 P('احمد بن حنبل نے ابن عیینہ سے روایت کیا: لوگ کہتے تھے کہ قیس بن مسلم نے اتنے اتنے عرصے سے اللہ کی تعظیم کی وجہ سے آسمان کی طرف سر نہیں اٹھایا۔ امام ذہبی نے لکھا: آسمان کی طرف سر اٹھانا مسلمان کے لیے اس لیے ضروری ہے کہ وہ نماز کے اوقات اور ان ستاروں کو پہچان سکے جن سے راستہ ملتا ہے، واللہ اعلم۔ ('+N+')',[5,7]),
 P('امام ذہبی نے لکھا: ان کی وفات 120 ہجری میں ہوئی۔',[6]))
out=[{'replace':263,'ur':'قیس بن مسلم جدلی رحمہ اللہ','ar':'قيس بن مسلم الجدلي رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/164)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/213_qays_muslim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
