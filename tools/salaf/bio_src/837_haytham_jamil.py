#!/usr/bin/env python3
"""Writes tools/salaf/bio/837_haytham_jamil.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1913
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
 P('شہرت: حافظ، امام، کبیر، ثبت، ابو سہل ہیثم بن جمیل انطاکی (اصلاً بغدادی) رحمہ اللہ۔',[0]),
 P('انہوں نے حماد بن سلمہ، لیث، زہیر بن معاویہ، مالک بن انس، شریک، مندل بن علی اور ان کے طبقے سے روایت کی۔ ان سے احمد بن حنبل، محمد بن یحییٰ ذہلی، محمد بن عوف، یوسف بن مسلم اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل',
 P('دارقطنی نے کہا: ثقہ، حافظ ہیں۔ احمد عجلی نے کہا: ثقہ، صاحب سنت ہیں۔ ابو احمد بن عدی نے کہا: وہ حافظ نہیں، ثقات پر غلطی کر جاتے ہیں، اور مجھے امید ہے کہ وہ جان بوجھ کر جھوٹ نہیں بولتے۔',[3,4,5])),
part('وفات',
 P('عبد الباقی بن قانع نے کہا: ان کی وفات 213 ہجری میں ہوئی۔',[6])),
out=[{'replace':902,'ur':'ہیثم بن جمیل انطاکی رحمہ اللہ','ar':'الهيثم بن جميل الأنطاكي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/837_haytham_jamil.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
