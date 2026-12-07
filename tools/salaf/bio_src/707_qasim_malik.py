#!/usr/bin/env python3
"""Writes tools/salaf/bio/707_qasim_malik.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1686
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
 P('شہرت: ابو جعفر قاسم بن مالک مزنی کوفی رحمہ اللہ؛ امام، محدث، مسند۔',[0]),
 P('انہوں نے عاصم بن کلیب، حصین بن عبد الرحمن، مختار بن فلفل اور ایوب بن عائذ سے روایت کی۔ ان سے احمد بن حنبل، عمرو ناقد، ابو خیثمہ، سعید بن محمد جرمی، یعقوب دورقی، حسن بن عرفہ اور دوسروں نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال اور وفات',
 P('احمد عجلی نے انہیں ثقہ قرار دیا؛ بخاری اور مسلم نے ان کی حدیث صحیحین میں نقل کی۔ ابو حاتم نے کہا: ان سے احتجاج نہیں کیا جاتا۔ زکریا ساجی نے کہا: ضعیف۔',[3,4,5,6]),
 P('امام ذہبی نے کہا: انہیں ضعیف کہنے کی کوئی وجہ نہیں، بلکہ وہ غندر کی پختگی کے درجے میں ہیں۔ ان کی وفات 190 اور اس کے اوپر چند سال (نیف و تسعین و مائۃ) میں ہوئی، سال متعین نہیں۔ جماعت (ابو داود کے سوا) نے ان سے روایت لی ہے۔',[7,8,9]))
out=[{'replace':764,'ur':'قاسم بن مالک مزنی رحمہ اللہ','ar':'القاسم بن مالك المزني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/707_qasim_malik.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
