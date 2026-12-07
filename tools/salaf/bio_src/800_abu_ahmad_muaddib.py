#!/usr/bin/env python3
"""Writes tools/salaf/bio/800_abu_ahmad_muaddib.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1858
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
 P('شہرت: امام، حافظ، ثقہ، ابو احمد حسین بن محمد بن بہرام مروذی مؤدب، بغداد میں مقیم رحمہ اللہ۔ وہ علمائے حدیث میں سے تھے۔',[0,2]),
 P('انہوں نے ابن ابی ذئب، جریر بن حازم، شیبان نحوی، اسرائیل بن یونس، ابو غسان محمد بن مطرف، سلیمان بن قرم اور ایک جماعت سے روایت کی۔ ان سے امام احمد بن حنبل، یحییٰ بن معین، ابو خیثمہ، عبد الرحمٰن بن مہدی (جو ان کے شیوخ میں سے ہیں)، محمد بن یحییٰ ذہلی، یعقوب بن شیبہ، عباس دوری، ابراہیم حربی، حنبل بن اسحاق اور بہت سوں نے روایت کی۔',[1,3])),
part('جرح و تعدیل',
 P('معاویہ بن صالح اشعری نے کہا: مجھ سے امام احمد بن حنبل نے کہا: ابو احمد حسین بن محمد سے لکھو۔ اور امام احمد میرے ساتھ ان کے پاس آئے تاکہ ان سے کہیں کہ مجھے حدیث سنائیں۔',[4,5]),
 P('محمد بن سعد نے کہا: ثقہ ہیں۔ امام نسائی نے کہا: ان میں کوئی حرج نہیں۔ امام ذہبی نے لکھا کہ ان کی حدیث اصول ستہ میں ہے۔',[6,7,11])),
part('وفات',
 P('ان کی وفات کے سال میں اختلاف ہے: حنبل نے کہا 213 ہجری، اور مطین نے کہا 214 ہجری۔ امام ذہبی نے لکھا: وہ ستر یا اسی کے درمیان کی عمر کے تھے۔ ہم نے کسی سال کو اختیار نہیں کیا۔',[8,9,10,11])),
out=[{'replace':863,'ur':'ابو احمد مؤدب مروذی رحمہ اللہ','ar':'أبو أحمد المؤدب المروذي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/800_abu_ahmad_muaddib.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
