#!/usr/bin/env python3
"""Writes tools/salaf/bio/645_abda_sulayman.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1573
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
 P('شہرت: ابو محمد عبدہ بن سلیمان کلابی کوفی رحمہ اللہ',[0]),
 P('درجہ: حافظ، حجت، قدوہ',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے عاصم احول، ہشام بن عروہ، اسماعیل بن ابی خالد، اعمش اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے احمد، ابن راہویہ، ابو خیثمہ، ابو کریب، ابو سعید اشج اور دوسروں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل نے کہا: وہ ثقہ ثقہ ہیں بلکہ اس سے بھی زیادہ، نیکی کے ساتھ، اور شدید فقر میں تھے؛ ان پر ایک پرانی پوستین تھی جو کچھ زیادہ قیمت نہ رکھتی تھی۔',[3]),
 P('عجلی نے کہا: ثقہ، صالح، قرآن والے، قرآن پڑھاتے تھے۔',[4]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ رجب کی تیسری تاریخ کو 188 ہجری میں کوفہ میں فوت ہوئے اور ان کے رشتہ دار محدث محمد بن ربیعہ کلابی نے ان کی نماز جنازہ پڑھائی۔',[5]))
out=[{'replace':701,'ur':'عبدہ بن سلیمان کلابی رحمہ اللہ','ar':'عبدة بن سليمان الكلابي رحمه الله (ت ١٨٨هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/645_abda_sulayman.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
