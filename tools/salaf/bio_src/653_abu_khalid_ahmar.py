#!/usr/bin/env python3
"""Writes tools/salaf/bio/653_abu_khalid_ahmar.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1587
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
 P('شہرت: ابو خالد احمر سلیمان بن حیان ازدی کوفی رحمہ اللہ',[0]),
 P('درجہ: امام، حافظ؛ ائمۂ حدیث میں سے، اور علم کلام، رائے اور جدل سے دور رہنے والے۔',[0,12]),
 P('ان کی پیدائش جرجان میں 114 ہجری میں ہوئی۔',[1]))
part('اساتذہ اور شاگرد',
 P('انہوں نے حمید طویل، سلیمان تیمی، ہشام بن عروہ، لیث بن ابی سلیم، ابو مالک اشجعی، اسماعیل بن ابی خالد اور کئی دوسروں سے روایت کی۔',[2]),
 P('ان سے احمد بن حنبل، محمد بن عبد اللہ بن نمیر، ابو بکر بن ابی شیبہ، اسحاق بن راہویہ، ابو کریب، ابو سعید اشج، یوسف بن موسیٰ، ہناد اور حسن بن حماد سجادہ وغیرہ نے روایت کی۔',[3]))
part('ائمہ کے اقوال',
 P('عجلی نے کہا: ثقہ تھے، اور تاجروں کے لیے اجرت پر کام کرتے تھے۔',[4]),
 P('ابو حاتم نے کہا: صدوق ہیں اور ایک جماعت نے انہیں ثقہ کہا ہے۔',[5]),
 P('یحییٰ بن معین نے کہا: صدوق ہیں مگر حجت نہیں، اور ابن عدی نے اس میں ان کی موافقت کی؛ معاویہ بن صالح کی روایت میں ابن معین سے منقول ہے: ثقہ ہیں مگر ثبت نہیں۔',[6,7]),
 P('امام ذہبی نے فرمایا: وہ خیر اور دین کے ساتھ موصوف تھے؛ ان کی ایک لغزش ہے، وہ ابراہیم بن عبد اللہ بن حسن کے ساتھ نکلنا ہے؛ اور ان کی حدیث سب اصولوں میں حجت کے طور پر لی جاتی ہے۔',[8]))
part('ان کا قول',
 P('بشر حافی نے ابو خالد احمر سے سنا: ایک زمانہ آئے گا جب مصاحف بے کار پڑے رہیں گے اور لوگ حدیث اور رائے طلب کریں گے، اس سے بچو، کیونکہ وہ چہرے کو اڑا دیتی اور دل کو مشغول کرتی ہے۔ (یہ قول کتاب میں آگے مکمل نہیں؛ جتنا واضح تھا اتنا لکھا گیا۔)',[10]))
part('وفات',
 P('ان کی وفات 189 ہجری میں ہوئی۔',[9]))
out=[{'replace':709,'ur':'ابو خالد احمر رحمہ اللہ','ar':'أبو خالد الأحمر رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/653_abu_khalid_ahmar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
