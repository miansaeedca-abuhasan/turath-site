#!/usr/bin/env python3
"""Writes tools/salaf/bio/731_tanafisi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1744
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
 P('شہرت: محمد بن عبید بن ابی امیہ طنافسی کوفی، احدب، حافظ، یعلیٰ بن عبید کے بھائی رحمہ اللہ۔',[0]),
 P('انہوں نے اسماعیل بن ابی خالد، اعمش، یزید بن کیسان، عبید اللہ بن عمر، عوام بن حوشب، ادریس اودی، ثوری اور بہت سے لوگوں سے روایت کی۔ ان سے امام احمد بن حنبل، یحییٰ بن معین، اسحاق، ابن نمیر، ابن ابی شیبہ کے دونوں بیٹوں، ابو خیثمہ، احمد بن فرات، احمد بن سلیمان رہاوی اور دوسروں نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال',
 P('امام احمد اور یحییٰ بن معین نے کہا: عمر، محمد اور یعلیٰ، عبید کے بیٹے، ثقہ ہیں۔ دارقطنی نے کہا: عمر، یعلیٰ، محمد، ادریس اور ابراہیم، عبید کے بیٹے، سب ثقہ ہیں۔',[3,4]),
 P('صالح بن احمد نے اپنے والد امام احمد سے روایت کیا: محمد بن عبید غلطی کرتے تھے اور اپنی غلطی سے رجوع نہ کرتے تھے۔',[5]),
 P('ابن سعد نے کہا: محمد بن عبید مدت تک بغداد میں رہے، پھر کوفہ لوٹے اور یعلیٰ سے پہلے فوت ہوئے؛ ثقہ، کثیر الحدیث، سنت اور جماعت والے تھے۔',[6,7]),
 P('یعقوب سدوسی نے کہا: وہ ان لوگوں میں تھے جو عثمان کو علی پر مقدم کرتے تھے، اور کوفیوں میں ایسا کم لوگ کرتے تھے۔ عجلی نے کہا: ثقہ، عثمانی، ان کی چار ہزار احادیث ہیں جو انہیں یاد تھیں۔ علی بن مدینی نے کہا: وہ ہوشیار تھے۔',[8,13,14]),
 P('ابن عمار نے کہا: محمد بن عبید اور ان کے بھائی پختہ ہیں؛ ان میں سب سے بڑے حافظ یعلیٰ ہیں، حدیث کی سب سے زیادہ بصیرت والے محمد ہیں، اور عمر ان سب کے شیخ ہیں۔',[11]))
part('وفات',
 P('ابن سعد نے کہا: وہ 204 ہجری میں فوت ہوئے۔ خلیفہ بن خیاط اور ایک جماعت نے کہا: 205 ہجری میں فوت ہوئے۔ دونوں اقوال مذکور ہیں، ہم ان میں ترجیح نہیں دیتے۔',[6,9,10]))
out=[{'replace':790,'ur':'محمد بن عبید طنافسی رحمہ اللہ','ar':'محمد بن عبيد الطنافسي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/731_tanafisi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
