#!/usr/bin/env python3
"""Writes tools/salaf/bio/75_ibrahim_saad.json (Siyar row 756)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=765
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
 P('شہرت: ابراہیم بن سعد بن ابی وقاص زہری',[0]),
 P('نسبت: زہری، مدنی',[0]),
 PS('درجہ: تابعی، ثقہ، کثیر الحدیث (ابن سعد)',7,'168'),
 P('روایت: صحیح بخاری اور صحیح مسلم میں ان کی حدیث ہے',[0,1]),
 P('بیٹا: سعد بن ابراہیم، مدینہ کے قاضی',[0]))
part('تعارف',
 P('امام ذہبی نے لکھا: ابراہیم بن سعد زہری، مدینہ کے قاضی سعد بن ابراہیم کے والد ہیں۔ ان کی حدیث صحیحین میں ہے۔',[0,1]),
 PS('ابن سعد نے لکھا: ابراہیم نے علی رضی اللہ عنہ سے روایت کی، اور وہ ثقہ اور کثیر الحدیث تھے۔',7,'168'),
 PT('امام ذہبی نے لکھا: ابراہیم بن سعد کی روایت ہے؛ اور (ان کے بھائی) اسماعیل، عبد الرحمن اور یحییٰ کے حالات ابن سعد نے ذکر کیے ہیں۔',5,'194–196'))
part('نام، نسب',
 PS('ابن سعد نے لکھا: ابراہیم بن سعد بن ابی وقاص بن اہیب بن عبد مناف بن زہرہ، ان کی ماں زبراء ہیں۔ ان کی اولاد کا گمان ہے کہ وہ حارث بن یعمر بن شراحیل بن عبد عوف بن مالک بن جناب بن قیس بن ثعلبہ بن عکابہ بن صعب بن علی بن بکر بن وائل کی بیٹی تھیں اور وہ قید ہو کر (باندی بن کر) آئی تھیں۔',7,'168'))
part('اساتذہ اور مقام',
 PS('ابن سعد نے لکھا: ابراہیم نے علی رضی اللہ عنہ سے روایت کی۔',7,'168'),
 PS('ابن سعد نے لکھا: ابراہیم ثقہ اور کثیر الحدیث تھے۔',7,'168'))
part('اولاد اور حدیث',
 P('امام ذہبی نے لکھا: ان کا بیٹا سعد بن ابراہیم مدینہ کا قاضی تھا، اور ان کی حدیث (بخاری و مسلم) دونوں صحیحین میں ہے۔',[0,1]))
out=[{'replace':125,'ur':'ابراہیم بن سعد بن ابی وقاص رحمہ اللہ','ar':'إبراهيم بن سعد بن أبي وقاص رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/75_ibrahim_saad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
