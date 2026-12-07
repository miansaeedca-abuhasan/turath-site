#!/usr/bin/env python3
"""Writes tools/salaf/bio/705_saad_salt.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1681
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
 P('شہرت: ابو الصلت سعد بن الصلت بن برد بن اسلم بجلی کوفی رحمہ اللہ؛ قاضی، امام، محدث، فقیہ، شیراز کے قاضی، جریر بن عبد اللہ بجلی کے موالی میں سے۔ وہ شیراز میں مقیم رہے اور وہیں اپنی احادیث پھیلائیں۔',[0,1]),
 P('انہوں نے ہشام بن عروہ، اعمش، مطرف بن طریف، عیسیٰ بن عمر، ابان بن تغلب اور ان کے طبقے سے روایت کی۔ ان سے محمد بن عبد اللہ انصاری، یحییٰ بن عبد الحمید حمانی، ابو بکر بن ابی شیبہ اور ان کے نواسے اسحاق بن ابراہیم شاذان نے روایت کی۔',[2,3]))
part('ائمہ کے اقوال اور وفات',
 P('سفیان ثوری نے ان کے بارے میں پوچھا: سعد کا کیا ہوا؟ لوگوں نے کہا: وہ شیراز کے قاضی بنا دیے گئے۔ انہوں نے کہا: ایک موتی ہے جو گندگی میں جا گرا۔ (روایت کی سند پر سیر میں حکم مذکور نہیں۔)',[4,5]),
 P('امام ذہبی نے کہا: وہ صالح الحدیث ہیں اور مجھے کسی سے ان پر کوئی جرح معلوم نہیں۔ ان کی وفات 196 ہجری میں ہوئی۔',[6,10]))
out=[{'replace':762,'ur':'سعد بن صلت بجلی رحمہ اللہ','ar':'سعد بن الصلت البجلي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/705_saad_salt.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
