#!/usr/bin/env python3
"""Writes tools/salaf/bio/596_qasmali.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1470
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
 P('شہرت: عبد العزیز بن مسلم قسملی رحمہ اللہ',[0]),
 P('کنیت: ابو زید',[0]),
 P('درجہ: امام، عابد، ربانی، ثقہ راویوں میں سے ایک؛ خراسانی، پھر بصری',[0]),
 P('وفات: 167 ہجری',[5]))
part('اساتذہ اور شاگرد',
 P('انہوں نے عبد اللہ بن دینار، مطر وراق، ایوب، ابو ہارون عبدی، حصین بن عبد الرحمن اور دوسروں سے روایت کی۔',[1]),
 P('ان سے عقدی، قعنبی، عبید اللہ بن عائشہ اور دوسروں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('ابو عامر عقدی نے کہا: وہ عبادت گزاروں میں سے تھے۔',[2]),
 P('یحییٰ بن اسحاق سیلحینی نے کہا: میں نے ان سے سنا، اور وہ ابدال میں سے تھے۔ یہ سیلحینی کی اپنی رائے ہے، ہم اس پر حکم نہیں لکھتے۔',[3]),
 P('یحییٰ بن معین وغیرہ نے کہا: ثقہ ہیں۔',[4]))
part('وفات',
 P('عیشی نے کہا: ان کی وفات 167 ہجری میں ہوئی۔',[5]))
out=[{'replace':646,'ur':'عبد العزیز بن مسلم قسملی رحمہ اللہ','ar':'عبد العزيز بن مسلم القسملي رحمه الله (ت ١٦٧هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/596_qasmali.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
