#!/usr/bin/env python3
"""Writes tools/salaf/bio/761_ahmad_khalid.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1790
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
 P('شہرت: ابو سعید احمد بن خالد وہبی، حمصی، کندی (ان کے موالی میں سے) رحمہ اللہ۔ امام، محدث، ثقہ؛ محمد بن خالد کے بھائی۔ کہا گیا ہے کہ ان دونوں کے دادا کا نام موسیٰ تھا، اور یہ بھی کہا گیا کہ محمد۔',[0,1,2]),
 P('انہوں نے یونس بن ابی اسحاق، محمد بن اسحاق، شیبان نحوی، اسرائیل بن یونس، عبد العزیز بن ماجشون اور دوسروں سے روایت کی۔ امام ذہبی نے کہا: میں نے ان کی ابو بکر بن ابی مریم اور حریز بن عثمان سے روایت نہیں دیکھی۔',[3,4,5]),
 P('ان سے بخاری نے اپنی «صحیح» میں، اور محمد بن یحییٰ ذہلی، سلمہ بن شبیب، محمد بن مصفیٰ، عمرو بن عثمان، ان کے بھائی یحییٰ بن عثمان، محمد بن خالد بن خلی، صفوان بن عمرو صغیر اور دوسروں نے روایت کی۔',[6]))
part('ائمہ کے اقوال اور وفات',
 P('ابو زرعہ دمشقی نے یحییٰ بن معین سے روایت کیا کہ وہ ثقہ ہیں۔',[7]),
 P('ابن ابی عاصم نے کہا: وہ 214 ہجری میں فوت ہوئے۔ امام ذہبی نے کہا: وفات کے وقت ان کی عمر نوے کے عشرے میں تھی؛ ان کی بعض عالی سندیں ہمیں طبرانی کی کتابوں میں ملتی ہیں۔',[8,9,10]))
out=[{'replace':821,'ur':'احمد بن خالد وہبی حمصی رحمہ اللہ','ar':'أحمد بن خالد الوهبي الحمصي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/761_ahmad_khalid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
