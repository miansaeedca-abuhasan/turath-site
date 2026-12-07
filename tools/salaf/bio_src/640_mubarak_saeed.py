#!/usr/bin/env python3
"""Writes tools/salaf/bio/640_mubarak_saeed.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1566
S=segs(row(R));PG=locate(S)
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
 P('شہرت: ابو عبد الرحمن مبارک بن سعید بن مسروق ثوری کوفی، نابینا، بغداد میں مقیم رحمہ اللہ؛ وہ سفیان ثوری کے بھائی ہیں',[0,5]),
 P('درجہ: فقیہ، محدث',[0]))
part('اساتذہ، شاگرد اور حکم',
 P('انہوں نے اپنے والد، عاصم بن ابی النجود اور دوسروں سے روایت کی۔',[1]),
 P('ان سے ابن المبارک (باوجود اپنے مقام کے)، ابو النضر، یحیی بن یحیی، یحیی بن معین، حسن بن عرفہ اور دوسروں نے روایت کی۔',[2]),
 P('امام ذہبی نے لکھا: ان کی حدیث «جزء ابن عرفہ» میں بلند سند سے ملتی ہے، اور وہ ثقہ، صالح الحدیث ہیں۔',[3]))
part('وفات',
 P('وہ 180 ہجری میں فوت ہوئے۔',[4]))
out=[{'replace':696,'ur':'مبارک بن سعید ثوری رحمہ اللہ','ar':'مبارك بن سعيد الثوري رحمه الله (ت ١٨٠هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/640_mubarak_saeed.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
