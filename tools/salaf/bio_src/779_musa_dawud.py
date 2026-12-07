#!/usr/bin/env python3
"""Writes tools/salaf/bio/779_musa_dawud.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1823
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
 P('شہرت: شیخ، امام، ثقہ، ابو عبد اللہ ضبی، طرسوسی، اصلاً کوفی، خلقانی، بغداد کے مقیم، پھر طرسوس کے قاضی اور عالم رحمہ اللہ۔',[0]),
 P('انہوں نے شعبہ، سفیان، مبارک بن فضالہ، حماد بن سلمہ، عبد العزیز بن ماجشون، زہیر بن معاویہ، نافع بن عمر اور ایک جماعت سے سنا۔ ان سے احمد بن حنبل، حجاج بن شاعر، ذہلی، محمد بن یحییٰ ازدی، عباس دوری اور بہت سے لوگوں نے روایت کی۔',[1,2]),
 P('کئی علماء نے انہیں ثقہ کہا اور امام مسلم نے ان سے حجت پکڑی۔',[3])),
part('علماء کے اقوال',
 P('محمد بن عبد اللہ بن عمار نے کہا: وہ زاہد، ثقہ، صاحب حدیث تھے۔ وہ مصیصہ کے قاضی بھی رہے۔',[4,5]),
 P('دارقطنی نے کہا: وہ بہت تصانیف والے، مامون تھے، سرحدی شہروں کے قاضی رہے۔',[6]),
 P('ابن سعد نے «الطبقات» میں کہا: وہ ثقہ، صاحب حدیث تھے، طرسوس کے قاضی رہے اور وہیں 217 ہجری میں فوت ہوئے۔',[7]),
 P('امام ذہبی نے کہا: صحیح مسلم میں نماز کے باب میں ان کی ایک ہی حدیث ہے، اور ان سے آخری روایت کرنے والے بشر بن موسیٰ اسدی ہیں؛ ابو داود، نسائی اور ابن ماجہ نے بھی ان کی روایت لی۔',[8])),
out=[{'replace':842,'ur':'موسیٰ بن داود ضبی رحمہ اللہ','ar':'موسى بن داود الضبي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/779_musa_dawud.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
