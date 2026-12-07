#!/usr/bin/env python3
"""Writes tools/salaf/bio/833_awaqi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1908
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
 P('شہرت: امام، حافظ، ابو بکر محمد بن سنان باہلی بصری عوقی رحمہ اللہ۔ «عوقہ» ازد کی ایک شاخ ہے جس میں وہ ٹھہرے تھے۔',[0,1]),
 P('انہوں نے ابراہیم بن طہمان، جریر بن حازم، فلیح بن سلیمان، ہمام بن یحییٰ، یزید بن ابراہیم تستری، سلیم بن حیان اور دوسروں سے روایت کی۔ ان سے امام بخاری، ابو داؤد، ابو قلابہ رقاشی، اسماعیل سمویہ، حفص بن عمر رقی اور دوسروں نے روایت کی؛ ترمذی اور ابن ماجہ نے ایک واسطے سے ان سے روایت لی۔',[2,3])),
part('جرح و تعدیل',
 P('یحییٰ بن معین نے ان کی توثیق کی۔ ابو حاتم نے کہا: صدوق ہیں۔',[5,6])),
part('وفات',
 P('ابن ابی عاصم وغیرہ نے کہا: ان کی وفات 223 ہجری میں ہوئی۔ امام ذہبی نے کہا: وہ نوے کی دہائی میں فوت ہوئے۔',[7,8])),
out=[{'replace':898,'ur':'عوقی محمد بن سنان رحمہ اللہ','ar':'العوقي محمد بن سنان رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/833_awaqi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
