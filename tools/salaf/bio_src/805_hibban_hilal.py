#!/usr/bin/env python3
"""Writes tools/salaf/bio/805_hibban_hilal.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1866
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
 P('شہرت: امام، حافظ، حجت، ابو حبیب حبان بن ہلال باہلی (اور کہا گیا: کنانی) بصری رحمہ اللہ۔ ان کی ولادت تقریباً 130 ہجری میں ہوئی۔',[0,10]),
 P('انہوں نے شعبہ، معمر بن راشد، سلم بن زریر، ہمام بن یحییٰ، ابان بن یزید، جویریہ بن اسماء، حماد بن سلمہ اور دوسروں سے روایت کی۔ ان سے امام احمد، اسحاق کوسج، احمد بن سعید دارمی، عبد بن حمید، ابو محمد دارمی، محمد بن حسین حنینی، یعقوب فسوی اور بہت سوں نے روایت کی۔ وہ معمر سے روایت کرنے والوں میں آخری تھے۔',[1,2,9]),
 P('انہوں نے اپنی وفات سے چند سال پہلے روایت چھوڑ دی تھی، اس لیے امام بخاری اور ابو حاتم نے ان سے سماع نہیں کیا۔',[3])),
part('جرح و تعدیل',
 P('یحییٰ بن معین اور امام احمد بن حنبل نے ان کی توثیق کی۔ امام احمد نے کہا: بصرہ میں ثبت کے معاملے میں حبان پر انتہا ہے۔ ابن سعد نے کہا: ثقہ، حجت، ثبت تھے اور وفات سے پہلے حدیث بیان کرنے سے رک گئے تھے۔',[4,5,7]),
 P('بکار بن قتیبہ نے کہا: میں نے حبان بن ہلال اور مازنی کے سوا کوئی نحوی نہیں دیکھا جو فقہاء سے مشابہ ہو۔',[8])),
part('وفات',
 P('ابن سعد نے کہا: ان کی وفات بصرہ میں رمضان 216 ہجری میں ہوئی۔',[6])),
out=[{'replace':868,'ur':'حبان بن ہلال باہلی رحمہ اللہ','ar':'حبان بن هلال الباهلي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/805_hibban_hilal.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
