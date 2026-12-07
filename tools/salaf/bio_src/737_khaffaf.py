#!/usr/bin/env python3
"""Writes tools/salaf/bio/737_khaffaf.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1752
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
 P('شہرت: ابو نصر عبد الوہاب بن عطاء بصری خفاف (بنو عجل کے آزاد کردہ غلام)، بغداد میں مقیم؛ امام، صدوق، عابد، محدث رحمہ اللہ۔',[0]),
 P('انہوں نے حمید طویل، سعید جریری، سلیمان تیمی، ابن عون، خالد حذاء، ثور بن یزید، اور سعید بن ابی عروبہ (جن سے بہت روایت کی) وغیرہ سے حدیث لی۔ ان سے قراءت احمد بن جبیر انطاکی اور خلف بن ہشام نے لی۔ ان سے امام احمد، عمرو ناقد، حسن بن محمد زعفرانی، عباس دوری، یحییٰ بن جعفر، حارث بن ابی اسامہ اور بہت سے لوگوں نے روایت کی۔',[1,2,3]))
part('ائمہ کے اقوال',
 P('ابن سعد نے کہا: کثیر الحدیث تھے، ابن ابی عروبہ کی صحبت میں رہے اور اسی سے پہچانے گئے۔ یحییٰ بن معین نے کہا: ثقہ؛ دارقطنی وغیرہ نے بھی یہی کہا۔ منقول ہے کہ وہ نیک بندے اور بہت رونے والے تھے۔ یحییٰ بن جعفر نے کہا: ہمیں پہنچا ہے کہ وہ سعید کے مستملی تھے اور سب سے زیادہ رونے والے تھے۔',[4,5,6,7,12]),
 P('امام بخاری نے کہا: «لیس بالقوی»۔ ابو حاتم نے کہا: ان کی حدیث لکھی جائے۔ ابو زرعہ نے کہا: وہ علی بن عاصم سے زیادہ نیک (درست) ہیں۔ امام احمد سے میمونی نے نقل کیا: ضعیف الحدیث، مضطرب۔ مگر امام احمد ہی سے یہ بھی منقول ہے کہ یحییٰ قطان ان کے بارے میں اچھی رائے رکھتے تھے، اور مروذی کے سوال پر امام احمد نے کہا: ثقہ تو یحییٰ قطان ہیں۔',[8,10,11,13,14,18]),
 P('امام ذہبی نے کہا: ان کی حدیث حسن کے درجے میں ہے۔',[19]))
part('وفات',
 P('وہ 204 ہجری کے آخر میں فوت ہوئے۔',[17]))
out=[{'replace':796,'ur':'عبد الوہاب بن عطاء خفاف رحمہ اللہ','ar':'عبد الوهاب بن عطاء الخفاف رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/737_khaffaf.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
