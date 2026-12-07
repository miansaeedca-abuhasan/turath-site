#!/usr/bin/env python3
"""Writes tools/salaf/bio/602_abu_shihab.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1481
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
 P('شہرت: ابو شہاب حناط عبد ربہ بن نافع کوفی مدائنی رحمہ اللہ (ابو شہاب اصغر)',[0,1,10]),
 P('درجہ: محدث',[0]),
 P('وفات: موصل میں؛ کہا گیا ہے کہ بلد میں، 172 ہجری (ایک قول 171 ہجری)',[7,8,9]))
part('اساتذہ اور شاگرد',
 P('انہوں نے علاء بن مسیب، اعمش، سلیمان شیبانی، یونس بن عبید، محمد بن سوقہ، ابن ابی لیلیٰ، عاصم احول، خالد حذاء، ابن ابی خالد اور دوسروں سے روایت کی۔',[2]),
 P('ان سے سعید بن منصور، سعدویہ، احمد بن یونس، خلف بن ہشام، محمد بن جعفر ورکانی اور دوسروں نے روایت کی۔',[3]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین نے انہیں ثقہ کہا۔ یحییٰ قطان نے کہا: وہ حافظ نہیں تھے۔ دوسروں نے کہا: وہ سچے، ورع اور فضل والے تھے۔',[4,5,6]),
 P('امام ذہبی نے لکھا: ابو شہاب حناط اکبر موسیٰ بن نافع ہیں جو مجاہد، سعید بن جبیر اور عطاء سے روایت کرتے ہیں اور ان سے یحییٰ قطان، ابو نعیم اور ابو الولید روایت کرتے ہیں؛ وہ ایک الگ شخص ہیں۔',[11,12,13]))
out=[{'replace':652,'ur':'ابو شہاب حناط عبد ربہ بن نافع رحمہ اللہ','ar':'أبو شهاب الحناط عبد ربه بن نافع رحمه الله (ت ١٧٢هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/602_abu_shihab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
