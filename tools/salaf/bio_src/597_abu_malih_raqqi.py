#!/usr/bin/env python3
"""Writes tools/salaf/bio/597_abu_malih_raqqi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1473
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
 P('شہرت: ابو ملیح حسن بن عمر رقی رحمہ اللہ (حسن بن عمرو بھی کہا گیا ہے)',[0,1]),
 P('درجہ: امام، محدث',[0]),
 P('پیدائش: تقریباً 90 ہجری',[6]),
 P('وفات: 181 ہجری، رقہ میں',[7]))
part('اساتذہ اور شاگرد',
 P('انہوں نے حج کیا اور عطاء بن ابی رباح کو دیکھا؛ امام ذہبی نے لکھا کہ میرا خیال نہیں کہ انہوں نے ان سے سنا ہو۔',[2]),
 P('انہوں نے میمون بن مہران، ابن شہاب زہری، عبد اللہ بن محمد بن عقیل، زیاد بن بیان اور ایک جماعت سے سنا۔',[3]),
 P('ان سے عبد اللہ بن جعفر رقی، عمرو بن خالد حرانی، ابراہیم بن مہدی مصیصی، ابو جعفر نفیلی، عبد الجبار بن عاصم، ابو نعیم عبید بن ہشام اور دوسروں نے روایت کی۔',[4]))
part('ائمہ کے اقوال',
 P('امام ذہبی نے لکھا: احمد بن حنبل اور ابو زرعہ نے انہیں ثقہ قرار دیا۔',[5]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات رقہ میں 181 ہجری میں ہوئی۔',[7]))
out=[{'replace':647,'ur':'ابو ملیح حسن بن عمر رقی رحمہ اللہ','ar':'أبو المليح الحسن بن عمر الرقي رحمه الله (ت ١٨١هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/597_abu_malih_raqqi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
