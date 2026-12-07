#!/usr/bin/env python3
"""Writes tools/salaf/bio/631_majishun.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1550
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
 P('شہرت: یوسف بن یعقوب بن ابی سلمہ ماجشون تیمی منکدری مدنی رحمہ اللہ (ان کے موالی میں سے)',[0]),
 P('کنیت: ابو سلمہ',[0]),
 P('درجہ: امام، محدث، معمر',[0]),
 P('وفات: 185 ہجری، عمر 88 سال',[8,9]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے والد، زہری، محمد بن المنکدر، صالح بن ابراہیم عوفی اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے علی بن المدینی، ابو مصعب، احمد بن حنبل، محمد بن ابی بکر مقدمی، سریج بن یونس، علی بن مسلم طوسی اور بہت سے لوگوں نے روایت کی۔',[2]),
 P('ان کے بھائی عبد العزیز بن یعقوب صدوق ہیں اور ابو حاتم نے کہا: ان میں کوئی حرج نہیں؛ وہ ابن المنکدر، اپنے والد اور زہری سے روایت کرتے ہیں۔ ان کے چچا کے بیٹے عبد العزیز بن عبد اللہ مدینہ میں امام مالک کے ساتھ مفتی تھے۔',[11,12,13,14,15]))
part('ائمہ کے اقوال',
 P('ابن معین اور ابو داود نے انہیں ثقہ کہا۔ ابن معین نے کہا: ہم یوسف ماجشون کے پاس آتے تو وہ ہمیں حدیث بیان کرتے اور ان کی باندیاں دوسرے گھر میں سازوں پر بجا رہی ہوتیں۔ امام ذہبی نے کہا: اہل مدینہ غناء میں رخصت دیتے ہیں اور اس میں نرمی میں مشہور ہیں۔',[3,5,6]))
part('ان کی بیان کردہ ایک نصیحت',
 P('عفان نے کہا: یوسف ماجشون نے بیان کیا کہ ابن شہاب نے ہم سے جو نوجوان تھے کہا: اپنی کم عمری کی وجہ سے اپنے آپ کو حقیر نہ سمجھو، کیونکہ عمر بن الخطاب رضی اللہ عنہ پر جب کوئی معاملہ آتا تو نوجوانوں کو بلا کر ان سے مشورہ کرتے، ان کی عقلوں کی تیزی چاہتے ہوئے۔',[10]))
part('وفات',
 P('امام ذہبی نے لکھا: یوسف بن الماجشون 185 ہجری میں فوت ہوئے، اور وہ اٹھاسی سال زندہ رہے۔',[8,9]))
out=[{'replace':687,'ur':'یوسف بن یعقوب ماجشون رحمہ اللہ','ar':'يوسف بن يعقوب الماجشون رحمه الله (ت ١٨٥هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/631_majishun.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
