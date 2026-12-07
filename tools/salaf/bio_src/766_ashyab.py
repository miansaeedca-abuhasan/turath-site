#!/usr/bin/env python3
"""Writes tools/salaf/bio/766_ashyab.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1798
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
 P('شہرت: ابو علی حسن بن موسیٰ اشیب بغدادی، قاضیِ موصل رحمہ اللہ۔ امام، فقیہ، حافظ، ثقہ۔ ان کی پیدائش 130 ہجری سے کچھ اوپر کے سالوں میں ہوئی۔',[0,1]),
 P('انہوں نے ابن ابی ذئب، حریز بن عثمان، شعبہ، شیبان، حماد بن سلمہ، زہیر بن معاویہ، حماد بن زید اور دوسروں سے سنا؛ اور ان سے احمد بن حنبل، ابو خیثمہ، احمد بن منیع، حجاج بن شاعر، عبد بن حمید، ابو اسحاق جوزجانی، محمد بن احمد بن ابی العوام، حارث بن ابی اسامہ، بشر بن موسیٰ، اسحاق بن حسن حربی اور بہت سے لوگوں نے روایت کی۔',[2,3]),
 P('وہ حمص اور طبرستان کے قاضی رہے، پھر موصل کے قاضی ہوئے؛ وہ علم کے برتنوں میں سے تھے اور کسی کی تقلید نہیں کرتے تھے۔ ابن سعد نے کہا: وہ ہارون رشید کی طرف سے حمص اور موصل کے قاضی بنے، پھر بغداد آئے یہاں تک کہ مامون نے انہیں طبرستان کی قضاء سونپی، وہ اس طرف روانہ ہوئے تو رے میں فوت ہو گئے۔',[5,10]))
part('ائمہ کے اقوال اور وفات',
 P('یحییٰ بن معین اور دوسروں نے انہیں ثقہ قرار دیا۔',[4]),
 P('محمد بن عبد اللہ بن عمار حافظ نے بیان کیا کہ موصل میں ایک ویران گرجا تھا؛ نصاریٰ حسن اشیب کے پاس آئے اور ایک لاکھ درہم جمع کیے کہ وہ اس کی تعمیر کا فیصلہ کر دیں۔ انہوں نے کہا: مال کسی گواہ کے پاس رکھ دو۔ جب لوگ جامع مسجد میں حاضر ہوئے تو کہا: گواہ رہو کہ میں نے فیصلہ کیا کہ وہ تعمیر نہیں کیا جائے گا۔ نصاریٰ چلے گئے اور انہوں نے ان کا مال واپس کر دیا۔',[6,7,8]),
 P('ابو حاتم نے کہا: اشیب رے میں فوت ہوئے اور میں ان کے جنازے میں حاضر ہوا۔ ابن سعد نے کہا: ان کی وفات ربیع الاول 209 ہجری میں ہوئی۔',[9,10]))
out=[{'replace':828,'ur':'اشیب حسن بن موسیٰ بغدادی رحمہ اللہ','ar':'الأشيب الحسن بن موسى البغدادي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/766_ashyab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
