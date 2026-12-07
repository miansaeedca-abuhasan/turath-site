#!/usr/bin/env python3
"""Writes tools/salaf/bio/675_khalid_harith.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1623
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
 P('شہرت: ابو عثمان خالد بن الحارث بن عبید ہجیمی بصری رحمہ اللہ؛ حافظ، حجت، امام۔ بنو الہجیم بنو العنبر میں سے اور وہ تمیم میں سے ہیں۔',[0,1,2]),
 P('انہوں نے ہشام بن عروہ، حمید طویل، ایوب، اشعث بن عبد الملک حمرانی، عبد الملک بن ابی سلیمان، عوف، ابن عون اور دوسروں سے روایت کی۔',[3]),
 P('امام ذہبی نے کہا: وہ علم کے برتنوں میں سے، بہت تحقیق کرنے والے، عمدہ اتقان والے اور پختہ دینداری والے تھے۔',[4]),
 P('ان سے شعبہ (جو ان کے شیوخ میں سے ہیں)، مسدد، احمد بن حنبل، ابن المدینی، عمرو بن علی، اسحاق بن راہویہ، محمد بن المثنیٰ، نصر بن علی اور دوسروں نے روایت کی۔',[5]))
part('ائمہ کے اقوال',
 P('یحییٰ قطان نے کہا: میں نے سفیان اور خالد بن الحارث سے بہتر کسی کو نہیں دیکھا۔',[6]),
 P('امام احمد نے کہا: بصرہ میں تثبت (پختگی) میں ان پر انتہا ہے۔',[7]),
 P('ابو زرعہ نے کہا: انہیں «خالد الصدوق» کہا جاتا تھا۔ ابو حاتم نے کہا: ثقہ، امام۔ نسائی نے کہا: ثقہ، ثبت۔',[9,10,11]))
part('ولادت و وفات',
 P('عمرو بن علی نے کہا: ان کی پیدائش 120 ہجری میں اور وفات 186 ہجری میں ہوئی؛ میں نے ان کے جنازے میں معتمر اور بشر بن المفضل کو دیکھا۔ ابن سعد نے کہا: وہ بصرہ میں 186 ہجری میں فوت ہوئے۔',[12,13]))
out=[{'replace':731,'ur':'خالد بن الحارث ہجیمی رحمہ اللہ','ar':'خالد بن الحارث الهجيمي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/675_khalid_harith.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
