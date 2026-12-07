#!/usr/bin/env python3
"""Writes tools/salaf/bio/630_hiql.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1549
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
 P('شہرت: ہقل بن زیاد سکسکی دمشقی رحمہ اللہ (نام محمد؛ ایک قول: عبد اللہ؛ لقب: ہقل)',[0,5,6]),
 P('کنیت: ابو عبد اللہ',[0]),
 P('درجہ: امام، مفتی، امام اوزاعی کے کاتب اور شاگرد',[0]),
 P('وفات: 179 ہجری، بیروت',[9]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ہشام بن حسان، مثنیٰ بن صباح، طلحہ بن عمرو مکی، حریز بن عثمان، اوزاعی اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے لیث بن سعد نے (جو ان سے بڑے ہیں)، ابو صالح کاتب اللیث، ابو مسہر غسانی، حکم بن موسیٰ، ہشام بن عمار، سلیمان بن عبد الرحمن، علی بن حجر اور ایک جماعت نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین نے کہا: شام میں ہقل سے زیادہ ثقہ کوئی نہ تھا۔ احمد بن حنبل نے کہا: اوزاعی کی حدیث ہقل سے زیادہ ثقہ کسی سے نہیں لکھی جاتی۔ فسوی نے کہا: وہ اوزاعی کے شاگردوں میں سب سے بلند ہیں۔',[3,7,8]),
 P('مروان طاطری نے کہا: ہقل لوگوں میں اوزاعی، ان کی مجلس اور ان کے فتاویٰ کو سب سے زیادہ جاننے والے تھے۔',[4]))
part('وفات',
 P('ابو سعید بن یونس نے کہا: ہقل مصر آئے اور وہاں کے لوگوں نے ان سے لکھا، اور وہ بیروت میں 179 ہجری میں فوت ہوئے۔ امام ذہبی نے کہا: ابو مسہر سے بھی ان کی وفات کی تاریخ یہی روایت ہوئی، ان کی پیدائش ہم تک نہیں پہنچی، مگر وہ بڑھاپے کے قریب فوت ہوئے۔',[9,10]))
out=[{'replace':686,'ur':'ہقل بن زیاد دمشقی رحمہ اللہ','ar':'الهقل بن زياد الدمشقي رحمه الله (ت ١٧٩هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/630_hiql.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
