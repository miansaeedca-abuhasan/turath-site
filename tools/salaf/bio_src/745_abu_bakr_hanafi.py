#!/usr/bin/env python3
"""Writes tools/salaf/bio/745_abu_bakr_hanafi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1763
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
 P('شہرت: ابو بکر حنفی عبد الکبیر بن عبد المجید بصری رحمہ اللہ، ائمۂ حدیث میں سے تھے۔',[0,2]),
 P('انہوں نے خثیم بن عراک، اسامہ بن زید لیثی، عبد الحمید بن جعفر، یونس بن ابی اسحاق، سعید بن ابی عروبہ، ضحاک بن عثمان، افلح بن حمید اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے احمد بن حنبل، اسحاق، ابن مدینی، بندار، محمد بن مثنیٰ، اسحاق کوسج، محمد بن یحییٰ، کدیمی اور بہت سے لوگوں نے روایت کی۔',[3]))
part('ائمہ کے اقوال اور وفات',
 P('احمد بن حنبل اور دوسرے ائمہ نے انہیں ثقہ قرار دیا۔',[4]),
 P('وہ 204 ہجری میں فوت ہوئے۔',[5]))
out=[{'replace':804,'ur':'ابوبکر حنفی عبدالکبیر بن عبدالمجید رحمہ اللہ','ar':'أبو بكر الحنفي عبد الكبير بن عبد المجيد رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/745_abu_bakr_hanafi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
