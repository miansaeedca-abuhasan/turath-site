#!/usr/bin/env python3
"""Writes tools/salaf/bio/755_abdulsamad_warith.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1779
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
 P('شہرت: ابو سہل عبد الصمد بن عبد الوارث بن سعید بن ذکوان تمیمی، عنبری (ان کے موالی میں سے)، بصری، تنوری رحمہ اللہ۔ امام، حافظ، ثقہ۔',[0]),
 P('انہوں نے اپنے والد سے ان کی تصانیف کے ساتھ روایت کی، اور ہشام دستوائی، عکرمہ بن عمار، ابو خلدہ خالد بن دینار، اسماعیل بن مسلم عبدی، ربیعہ بن کلثوم، ابان بن یزید، شعبہ، ہمام، حرب بن شداد، حرب بن میمون، حرب بن ابی العالیہ اور بصریوں کی ایک جماعت سے روایت کی۔',[1,2]),
 P('ان سے یحییٰ بن معین، اسحاق، احمد، بندار، ہارون حمال، عبد بن حمید، محمد بن یحییٰ ذہلی، حجاج بن شاعر، ابو قلابہ رقاشی، ان کے بیٹے عبد الوارث بن عبد الصمد اور دوسروں نے روایت کی۔',[3]))
part('ائمہ کے اقوال اور وفات',
 P('ابو حاتم نے کہا: صدوق۔',[4]),
 P('ابن سعد اور ایک جماعت نے کہا: وہ 207 ہجری میں فوت ہوئے۔',[5]))
out=[{'replace':814,'ur':'عبدالصمد بن عبدالوارث تنوری رحمہ اللہ','ar':'عبد الصمد بن عبد الوارث التنوري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/755_abdulsamad_warith.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
