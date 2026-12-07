#!/usr/bin/env python3
"""Writes tools/salaf/bio/678_yahya_umawi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1629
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
 P('شہرت: ابو ایوب یحییٰ بن سعید بن ابان اموی قرشی کوفی رحمہ اللہ؛ امام، محدث، ثقہ، نبیل۔ ان کے کئی بھائی تھے اور وہ «المغازی» کے مصنف سعید بن یحییٰ اموی کے والد ہیں۔',[0,1,2,3]),
 P('ان کی ولادت تقریباً 110 ہجری کے بعد (دہائی کے اوائل میں، «بضع عشرہ و مائہ») ہوئی۔',[4]),
 P('انہوں نے یحییٰ بن سعید انصاری، ہشام بن عروہ، یزید بن عبد اللہ بن ابی بردہ، اعمش، اسماعیل بن ابی خالد، سفیان ثوری اور بہت سوں سے روایت کی، اور محمد بن اسحاق سے مغازی لی۔',[5,6]),
 P('ان سے احمد بن حنبل، سریج بن یونس، ان کے بیٹے سعید بن یحییٰ، حمید بن الربیع اور بہت سوں نے حدیث بیان کی۔',[7]))
part('ائمہ کے اقوال',
 P('امام احمد بن حنبل نے کہا: ان کے پاس اعمش سے غریب (منفرد) روایات ہیں اور ان میں کوئی حرج نہیں۔ ابن معین نے کہا: ثقہ۔ کئی ائمہ نے کہا: «لا بأس بہ»۔',[8,9,10]))
part('وفات',
 P('امام ذہبی نے کہا: وہ بغداد میں رہے، «الجمل» کے لقب سے معروف تھے اور 194 ہجری میں فوت ہوئے؛ ان سے ایک سال پہلے ان کے بھائی محمد فوت ہوئے۔ ان کے دوسرے بھائیوں میں عبید، عبد اللہ (لغوی، شاعر) اور عنبسہ بھی تھے۔',[11,12,13,14,15]))
out=[{'replace':735,'ur':'یحییٰ بن سعید اموی رحمہ اللہ','ar':'يحيى بن سعيد الأموي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/678_yahya_umawi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
