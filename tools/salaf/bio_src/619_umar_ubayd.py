#!/usr/bin/env python3
"""Writes tools/salaf/bio/619_umar_ubayd.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1528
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
 P('شہرت: عمر بن عبید بن ابی امیہ کوفی طنافسی رحمہ اللہ',[0]),
 P('درجہ: حافظ، ثقہ',[0,3]),
 P('خاندان: ان کے بھائی یعلیٰ، محمد اور ابراہیم بھی حافظ تھے، اور ابراہیم ان سب سے بڑے تھے۔',[0]),
 P('وفات: 185 ہجری',[5]))
part('اساتذہ اور شاگرد',
 P('انہوں نے آدم بن علی، سماک بن حرب، عبد الملک بن عمیر، منصور بن معتمر اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے ان کے دو بھائیوں یعلیٰ اور ابراہیم نے، اور احمد بن حنبل، محمد بن عبد اللہ بن نمیر، اسحاق بن راہویہ، زیاد بن ایوب، حسن بن عرفہ اور دوسروں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('امام ذہبی نے کہا: وہ ثقات میں سے تھے۔ ابو حاتم نے کہا: ان کا مقام صدق ہے۔',[3,4]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 185 ہجری میں ہوئی۔',[5]))
out=[{'replace':675,'ur':'عمر بن عبید طنافسی رحمہ اللہ','ar':'عمر بن عبيد الطنافسي رحمه الله (ت ١٨٥هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/619_umar_ubayd.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
