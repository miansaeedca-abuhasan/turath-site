#!/usr/bin/env python3
"""Writes tools/salaf/bio/109_umayr_saeed.json (Siyar row 810)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=810
S=segs(row(R));PG=locate(S,25)
def fn(sg):
    ps=sorted({PG[i][1] for i in sg});runs=[]
    for p in ps:
        if runs and p==runs[-1][1]+1: runs[-1][1]=p
        else: runs.append([p,p])
    return '{{سیر اعلام النبلاء، امام ذہبی، %d/%s}}'%(PG[sg[0]][0],'، '.join(str(a) if a==b else '%d–%d'%(a,b) for a,b in runs))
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
vol=PG[0][0]
part('شخصیت کا خلاصہ',
 P('شہرت: عمیر بن سعید نخعی کوفی رحمہ اللہ؛ علامت (خ، م، د، ق)',[0]),
 P('مقام: شیخ، ثقہ، فقیہ، معمر، باقی ماندہ (قدیم) لوگوں میں سے',[0]),
 P('نسبت: نخعی، کوفی',[0]),
 P('وفات: 115 ہجری (ابن سعد)',[4]))
part('اساتذہ',
 P('امام ذہبی نے لکھا: انہوں نے ابن مسعود، علی، عمار بن یاسر، ابو مسعود، سعد بن ابی وقاص رضی اللہ عنہم اور ایک جماعت سے روایت کی۔',[1]),
 PS('ابن سعد نے لکھا: انہوں نے علی، عبد اللہ (بن مسعود)، عمار اور ابو موسیٰ رضی اللہ عنہم سے روایت کی۔',8,'290'))
part('شاگرد',
 P('ان سے ابو حصین عثمان بن عاصم، اعمش، اشعث بن سوار، حجاج بن ارطاۃ، فطر بن خلیفہ، مسعر بن کدام اور دوسروں نے روایت کی۔',[2]))
part('زمانہ',
 PS('ابن سعد نے لکھا: وہ باقی رہے یہاں تک کہ 115 ہجری میں خالد بن عبد اللہ کی کوفہ کی ولایت میں فوت ہوئے؛ محمد بن جابر حنفی نے انہیں پایا اور ان سے روایت کی۔',8,'290'))
part('ثقاہت',
 P('امام ذہبی نے لکھا: انہیں یحییٰ بن معین نے ثقہ قرار دیا۔',[3]),
 PS('ابن سعد نے لکھا: وہ ثقہ تھے اور ان کی احادیث ہیں۔',8,'290'),
 P('امام ذہبی نے لکھا: (یہ ان کی اپنی رائے ہے) غالباً انہوں نے سو سال سے تجاوز کیا۔',[5]))
part('وفات',
 P('امام ذہبی نے لکھا: ابن سعد نے کہا: وہ 115 ہجری میں فوت ہوئے۔',[4]),
 P('امام ذہبی نے لکھا: (یہ ان کی اپنی رائے ہے) غالباً وہ سو سال سے زیادہ جیے۔',[5]))
out=[{'replace':159,'ur':'عمیر بن سعید نخعی رحمہ اللہ','ar':'عمير بن سعيد النخعي رحمه الله (ت ١١٥هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/109_umayr_saeed.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
