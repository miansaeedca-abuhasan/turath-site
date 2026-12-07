#!/usr/bin/env python3
"""Writes tools/salaf/bio/664_abu_damra.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1607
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
 P('شہرت: ابو ضمرہ انس بن عیاض لیثی مدنی رحمہ اللہ',[0]),
 P('درجہ: امام، محدث، صدوق، معمّر (طویل عمر پانے والے)، مشایخ کی باقیات میں سے۔',[0,3]),
 P('ان کی ولادت 104 ہجری میں ہوئی؛ انہوں نے لمبی عمر پائی اور اپنے زمانے میں ممتاز رہے۔',[1,3]))
part('اساتذہ اور شاگرد',
 P('انہوں نے صفوان بن سلیم، ابو حازم اعرج، سہیل بن ابی صالح، ربیعہ الرائے، شریک بن ابی نمر، ہشام بن عروہ اور کئی دوسروں سے روایت کی۔',[2]),
 P('ان سے احمد بن حنبل، علی بن المدینی، احمد بن صالح، محمد بن عبد اللہ بن عبد الحکم اور بہت سے لوگوں نے روایت کی؛ اور ان کے ہم عصروں میں سے بقیہ بن ولید نے بھی ان سے روایت کی۔',[4,5]))
part('ائمہ کے اقوال',
 P('ابو زرعہ اور نسائی نے کہا: ان میں کوئی حرج نہیں۔',[6]),
 P('یونس بن عبد الاعلیٰ نے کہا: میں نے ابو ضمرہ سے زیادہ اچھے اخلاق والا اور اپنے علم کے بارے میں زیادہ سخی کوئی نہیں دیکھا؛ انہوں نے ہم سے کہا: اللہ کی قسم! اگر میرے لیے ممکن ہوتا کہ ایک ہی مجلس میں جو کچھ میرے پاس ہے سب بیان کر دوں تو ضرور کر دیتا۔',[7]))
part('وفات',
 P('امام ذہبی نے لکھا کہ وہ چھیانوے برس زندہ رہے اور 200 ہجری میں فوت ہوئے۔',[8]))
out=[{'replace':720,'ur':'ابو ضمرہ انس بن عیاض رحمہ اللہ','ar':'أبو ضمرة أنس بن عياض رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/664_abu_damra.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
