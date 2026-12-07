#!/usr/bin/env python3
"""Writes tools/salaf/bio/669_fadl_musa.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1617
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
 P('شہرت: ابو عبد اللہ فضل بن موسیٰ سینانی مروزی رحمہ اللہ؛ سینان مرو کے علاقے کا ایک گاؤں ہے۔',[0,1]),
 P('درجہ: امام، حافظ، ثبت۔',[0]),
 P('ان کی ولادت 115 ہجری میں ہوئی، وہ ابن المبارک سے عمر میں بڑے تھے اور ان کے بعد کچھ مدت زندہ رہے۔',[2]))
part('اساتذہ اور شاگرد',
 P('انہوں نے سفر کیا اور ہشام بن عروہ، اعمش، اسماعیل بن ابی خالد، عبید اللہ بن عمر، خثیم بن عراک، محمد بن عمرو بن علقمہ، حسین معلم، معمر بن راشد اور ان کے طبقے سے سنا۔',[3]),
 P('ان سے علی بن حجر، اسحاق بن راہویہ، یحییٰ بن اکثم، ابو عمار حسین بن حریث، علی بن خشرم، محمود بن غیلان، محمود بن آدم اور دوسروں نے روایت کی۔',[4]))
part('ائمہ کے اقوال',
 P('ابو نعیم ملائی نے کہا: وہ عبد اللہ بن المبارک سے زیادہ ثبت ہیں۔ وکیع نے کہا: ثقہ، صاحب سنت، میں انہیں پہچانتا ہوں۔',[5,6]),
 P('اسحاق بن راہویہ نے کہا: میں نے علم لکھا اور اپنے دل میں ان دو آدمیوں سے زیادہ قابل اعتماد کسی سے نہیں لکھا: فضل بن موسیٰ اور یحییٰ بن یحییٰ تمیمی۔',[11]),
 P('ان کا قول (حسین بن حریث کی روایت): حدیث کی طلب مفلسوں کا پیشہ ہے؛ میں نے اصحاب حدیث سے زیادہ ذلیل کوئی نہیں دیکھا۔ (یہ بات انہوں نے اپنے زمانے کے حالات کے بارے میں کہی؛ ہم اس کی شرح نہیں لکھتے۔)',[10]),
 P('انہوں نے مرو کے ایک عامل کا قصہ بیان کیا جو بھلکڑ تھا اور اس نے غلام کا نام ایسا رکھا کہ یاد رہے۔ (قصہ علی بن خشرم کی روایت سے ہے؛ سند کا حکم ہم نہیں لکھتے۔)',[7,8,9]))
part('وفات',
 P('محمد بن حمدویہ مروزی نے کہا: فضل سینانی اس رات فوت ہوئے جس رات ہرثمہ بن اعین خراسان کے والی بن کر داخل ہوئے، 11 ربیع الاول 192 ہجری کو۔',[12]))
out=[{'replace':725,'ur':'فضل بن موسیٰ سینانی رحمہ اللہ','ar':'الفضل بن موسى السيناني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/669_fadl_musa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
