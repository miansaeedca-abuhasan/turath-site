#!/usr/bin/env python3
"""Writes tools/salaf/bio/271_muhammad_ziyad.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1006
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
 P('محمد بن زیاد قرشی، جمحی، بصری رحمہ اللہ سیدنا عثمان بن مظعون رضی اللہ عنہ کے آزاد کردہ غلام تھے۔ امام ذہبی کے مطابق وہ اصلاً مدنی تھے اور بصرہ میں آ کر رہے۔ امام ذہبی نے ان کے نام کے ساتھ صحاح ستہ کی «ع» کی علامت لکھی ہے۔',[0,1])),
part('اساتذہ، شاگرد اور روایات',
 P('انہوں نے ام المومنین عائشہ رضی اللہ عنہا، ابو ہریرہ، عبداللہ بن عمر اور عبداللہ بن زبیر رضی اللہ عنہم سے روایت کی۔ امام ذہبی لکھتے ہیں کہ ان کی روایات تقریباً پچاس ہیں۔',[2,3]),
 P('ان سے یونس بن عبید، معمر، شعبہ، ابراہیم بن طہمان، ربیع بن مسلم، حماد بن زید اور دوسرے لوگوں نے روایت کی۔ امام ذہبی نے یہ بھی لکھا کہ ان کی عالی سندوں میں سے کچھ روایات ان تک پہنچی ہیں۔',[4,7])),
part('جرح و تعدیل',
 P('امام ذہبی کہتے ہیں کہ امام احمد اور دوسرے محدثین نے انہیں ثقہ قرار دیا۔',[5])),
part('وفات',
 P('امام ذہبی کہتے ہیں: ان کی وفات 120 ہجری سے کچھ اوپر (بیس اور کچھ سال بعد ایک سو) کے سال میں ہوئی۔ اس سے زیادہ تعین ان کے الفاظ میں نہیں۔',[6]))

out=[{'replace':321,'ur':'محمد بن زیاد جمحی رحمہ اللہ','ar':'محمد بن زياد الجمحي رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/262)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/271_muhammad_ziyad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
