#!/usr/bin/env python3
"""Writes tools/salaf/bio/603_abthar.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1482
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
 P('شہرت: عبثر بن قاسم زبیدی کوفی رحمہ اللہ',[0]),
 P('کنیت: ابو زبید',[0]),
 P('درجہ: امام، ثقہ',[0]),
 P('وفات: 178 ہجری',[4]))
part('اساتذہ اور شاگرد',
 P('انہوں نے حصین بن عبد الرحمن، مغیرہ، علاء بن مسیب، مطرف بن طریف، اشعث بن سوار اور اعمش سے روایت کی۔',[1]),
 P('ان سے خلف بزار، قتیبہ، ہناد، احمد بن ابراہیم موصلی اور ایک جماعت نے روایت کی، اور ان میں سے سب سے آخر میں وفات پانے والے ابو حصین عبد اللہ بن احمد بن عبد اللہ بن یونس ہیں۔',[2]))
part('ائمہ کے اقوال',
 P('ابو داود نے کہا: ثقہ ہیں، ثقہ ہیں۔',[3]),
 P('امام ذہبی نے لکھا کہ ترمذی اور ابن ماجہ نے ان کی ایک حدیث قتیبہ کے واسطے سے روایت کی ہے کہ جو شخص مر جائے اور اس پر ایک ماہ کے روزے باقی ہوں تو اس کی طرف سے ہر دن کے بدلے ایک مسکین کو کھانا کھلایا جائے؛ اور ترمذی نے کہا: صحیح یہ ہے کہ یہ موقوف ہے۔',[5,6,7]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 178 ہجری میں ہوئی۔',[4]))
out=[{'replace':653,'ur':'عبثر بن قاسم زبیدی کوفی رحمہ اللہ','ar':'عبثر بن القاسم أبو زبيد الزبيدي رحمه الله (ت ١٧٨هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/603_abthar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
