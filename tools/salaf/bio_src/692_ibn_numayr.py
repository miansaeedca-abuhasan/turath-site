#!/usr/bin/env python3
"""Writes tools/salaf/bio/692_ibn_numayr.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1652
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
 P('شہرت: ابو ہشام عبد اللہ بن نمیر ہمدانی خارفی (مولیٰ) کوفی رحمہ اللہ؛ حافظ، ثقہ، امام۔ ان کی ولادت 115 ہجری میں ہوئی۔',[0,1]),
 P('انہوں نے ہشام بن عروہ، اعمش، اشعث بن سوار، اسماعیل بن ابی خالد، زکریا بن ابی زائدہ، یزید بن ابی زیاد، عبید اللہ بن عمر عمری، ابراہیم بن فضل مخزومی اور اپنے طبقے کے بہت سے لوگوں سے روایت کی۔',[2]),
 P('ان سے احمد بن حنبل، یحییٰ بن معین، ابو شیبہ کے بیٹے، اسحاق کوسج، احمد بن فرات، علی بن حرب، حسن بن علی بن عفان، ابو عبیدہ بن ابی السفر اور بہت سے لوگوں نے روایت کی۔ ان کے بیٹے حافظ محمد بن عبد اللہ بن نمیر بھی ان سے روایت کرتے ہیں۔',[3,6]))
part('ائمہ کے اقوال اور وفات',
 P('امام ذہبی نے کہا: وہ علم کے برتنوں میں سے تھے۔ یحییٰ بن معین اور دوسروں نے انہیں ثقہ قرار دیا۔',[4,5]),
 P('ان کی وفات 199 ہجری میں ہوئی۔',[7]))
out=[{'replace':749,'ur':'عبد اللہ بن نمیر ہمدانی رحمہ اللہ','ar':'عبد الله بن نمير الهمداني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/692_ibn_numayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
