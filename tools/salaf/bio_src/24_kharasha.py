#!/usr/bin/env python3
"""Writes tools/salaf/bio/24_kharasha.json (Siyar row 659)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=677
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
 P('شہرت: خرشہ بن حر',[0]),
 P('رہائش: کوفہ (آ کر ٹھہرے)',[0]),
 P('درجہ: ثقہ بالاتفاق؛ سیدنا عمر رضی اللہ عنہ کی کفالت میں پلے یتیم',[0,3]),
 P('وفات: 74 ہجری',[4]))
part('تعارف',
 P('خرشہ بن حر رحمہ اللہ کوفہ میں آ کر ٹھہرے؛ ان کے بھائی سلامہ کو صحبت حاصل تھی، اور وہ خود یتیم تھے اور سیدنا عمر رضی اللہ عنہ کی گود میں پلے۔ ابن سعد نے ان کا نسب یوں لکھا: خرشہ بن حر بن قیس بن حصن بن حذیفہ بن بدر فزاری۔',[0]),
 PS('ابن سعد نے ذکر کیا کہ انہوں نے سیدنا عمر بن خطاب، سیدنا حذیفہ، سیدنا ابو ذر اور سیدنا عبداللہ بن سلام رضی اللہ عنہم سے روایت کی۔',8,'247'))
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا عمر، سیدنا ابو ذر غفاری اور سیدنا عبداللہ بن سلام رضی اللہ عنہم سے روایت کی۔',[1]),
 P('ان سے ربعی بن حراش، ابو زرعہ بجلی، مسیب بن رافع، سلیمان بن مسہر اور دوسروں نے روایت کی۔',[2]))
part('اہلِ علم کے اقوال',
 P('امام ذہبی نے لکھا: وہ بالاتفاق ثقہ ہیں۔',[3]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 74 ہجری میں ہوئی۔',[4]))
out=[{'replace':79,'ur':'خرشہ بن حر رحمہ اللہ','ar':'خرشة بن الحر رحمه الله (ت ٧٤هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d–%d)'%(vol,PG[0][1],PG[-1][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/24_kharasha.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
