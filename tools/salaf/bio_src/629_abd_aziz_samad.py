#!/usr/bin/env python3
"""Writes tools/salaf/bio/629_abd_aziz_samad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1548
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
 P('شہرت: عبد العزیز بن عبد الصمد عمی بصری رحمہ اللہ',[0]),
 P('کنیت: ابو عبد الصمد',[0]),
 P('درجہ: محدث، حافظ، ثبت',[0]),
 P('پیدائش: سو ہجری کے بعد',[1]),
 P('وفات: 187 ہجری',[8]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو عمران جونی، منصور بن معتمر، حصین بن عبد الرحمن، مطر وراق اور ایک جماعت سے روایت کی۔',[2]),
 P('ان سے احمد بن حنبل، اسحاق بن راہویہ، عمرو فلاس، بندار، ابن المثنیٰ، زیاد بن یحییٰ حسانی، حسن بن عرفہ، عبید اللہ قواریری اور بہت سے لوگوں نے روایت کی۔',[3]))
part('ائمہ کے اقوال',
 P('قواریری نے کہا: وہ حافظ تھے۔ احمد بن حنبل وغیرہ نے کہا: ثقہ تھے۔ عبد الرحمن بن مہدی نے ان کی وفات کے دن کہا: تیس سال سے تمہارا کوئی شیخ ان جیسا نہیں فوت ہوا۔',[4,5,6]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 187 ہجری میں ہوئی۔',[8]))
out=[{'replace':685,'ur':'عبد العزیز بن عبد الصمد عمی رحمہ اللہ','ar':'عبد العزيز بن عبد الصمد العمي رحمه الله (ت ١٨٧هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/629_abd_aziz_samad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
