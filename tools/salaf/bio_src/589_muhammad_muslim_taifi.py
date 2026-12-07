#!/usr/bin/env python3
"""Writes tools/salaf/bio/589_muhammad_muslim_taifi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1461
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
 P('شہرت: محمد بن مسلم طائفی مکی رحمہ اللہ',[0]),
 P('کنیت: ابو عبد اللہ',[0]),
 P('وفات: 177 ہجری',[6]))
part('اساتذہ اور شاگرد',
 P('انہوں نے عمرو بن دینار، ابن طاووس، ابراہیم بن میسرہ اور ایک جماعت سے روایت کی۔',[0]),
 P('ان سے اسد السنہ، قعنبی، یحییٰ بن یحییٰ، سعید بن ابی مریم، قتیبہ اور بہت سے لوگوں نے روایت کی۔',[1]))
part('ائمہ کے اقوال',
 P('ابن مہدی نے کہا: ان کی کتابیں صحیح ہیں۔',[2]),
 P('ابن عدی نے کہا: میں نے ان کی کوئی منکر حدیث نہیں دیکھی، اور ان کی کچھ غریب روایات ہیں۔',[3]),
 P('احمد بن حنبل نے کہا: ان کی حدیث کتنی کمزور ہے۔',[4]),
 P('معرف بن واصل نے کہا: میں نے امام ثوری کو طائفی سے لکھتے دیکھا۔',[5]),
 P('ان اقوال میں اختلاف ہے اور ہم کوئی فیصلہ نہیں لکھتے۔',[2,4]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 177 ہجری میں ہوئی۔',[6]))
out=[{'replace':639,'ur':'محمد بن مسلم طائفی مکی رحمہ اللہ','ar':'محمد بن مسلم الطائفي المكي رحمه الله (ت ١٧٧هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/589_muhammad_muslim_taifi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
