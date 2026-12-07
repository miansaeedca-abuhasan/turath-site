#!/usr/bin/env python3
"""Writes tools/salaf/bio/665_hakkam_salm.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1608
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
 P('شہرت: ابو عبد الرحمن حکام بن سلم کنانی رازی رحمہ اللہ',[0]),
 P('درجہ: امام، صادق؛ نبلاء علماء میں سے۔',[0,3]))
part('اساتذہ اور شاگرد',
 P('انہوں نے حمید طویل، اسماعیل بن ابی خالد، عبد الملک بن ابی سلیمان اور ان کے طبقے کے لوگوں سے سنا۔',[1]),
 P('ان سے یحییٰ بن معین، ابو بکر بن ابی شیبہ، ابن نمیر، محمد بن عمرو زنیج، محمد بن حمید رازی، حسن بن محمد زعفرانی، موسیٰ بن نصر اور دوسروں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('ابو حاتم اور دوسروں نے انہیں ثقہ قرار دیا۔',[4]))
part('وفات',
 P('وہ 190 ہجری میں مکہ میں فوت ہوئے، حج کے لیے آئے تھے؛ انہوں نے بغداد میں سنیہ کے مقام پر حدیث بیان کی؛ ان کی وفات یوم عرفہ سے پہلے ہوئی۔',[5]))
out=[{'replace':721,'ur':'حکام بن سلم کنانی رحمہ اللہ','ar':'حكام بن سلم الكناني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/665_hakkam_salm.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
