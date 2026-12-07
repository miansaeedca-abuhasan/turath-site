#!/usr/bin/env python3
"""Writes tools/salaf/bio/689_muhammad_abi_adi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1643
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
 P('شہرت: ابو عمر محمد بن ابراہیم بن ابی عدی سلمی بصری رحمہ اللہ (مولیٰ)؛ حافظ۔ کہا گیا ہے کہ ان کے بیٹے ابراہیم ہی ابو عدی ہیں۔ ان کی ولادت تقریباً 120 ہجری کے آس پاس ہوئی۔',[0,1,2]),
 P('انہوں نے حمید طویل، داود بن ابی ہند، حسین معلم، یزید بن ابی عبید، عوف اعرابی، ابن عون، سعید بن ابی عروبہ اور کئی دوسروں سے روایت کی۔',[3]),
 P('ان سے احمد بن حنبل، فلاس، حسن بن محمد زعفرانی، محمد بن بشار، محمد بن مثنیٰ اور دوسروں نے روایت کی۔',[4]))
part('ائمہ کے اقوال اور وفات',
 P('ابو حاتم رازی اور دوسروں نے انہیں ثقہ قرار دیا۔',[5]),
 P('وفات 194 ہجری میں ہوئی۔ امام ذہبی نے اسی سال فوت ہونے والوں میں حفص بن غیاث قاضی، عبد الوہاب ثقفی اور شقیق بلخی زاہد کے نام بھی ذکر کیے۔',[6,7]))
out=[{'replace':746,'ur':'محمد بن ابی عدی بصری رحمہ اللہ','ar':'محمد بن أبي عدي البصري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/689_muhammad_abi_adi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
