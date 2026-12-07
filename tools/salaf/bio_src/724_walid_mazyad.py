#!/usr/bin/env python3
"""Writes tools/salaf/bio/724_walid_mazyad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1728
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
 P('شہرت: ابو العباس ولید بن مزید عذری بیروتی، حافظ، ثقہ، فقیہ، امام اوزاعی کے ساتھی رحمہ اللہ۔ انہوں نے اوزاعی سے ان کی تصانیف لیں۔',[0,1]),
 P('انہوں نے عبد اللہ بن شوذب، عبد الرحمٰن بن یزید بن جابر، عثمان بن عطاء خراسانی، سعید بن عبد العزیز، عثمان بن ابی عاتکہ، مقاتل بن سلیمان اور دوسروں سے بھی روایت کی۔ ان سے ان کے بیٹے عباس بن ولید حافظ، ابو مسہر غسانی، دحیم، ابو عمیر عیسیٰ بن محمد رملی، احمد بن ابی حواری اور دوسروں نے روایت کی۔',[2,3]))
part('ائمہ کے اقوال',
 P('امام بخاری نے «التاریخ» میں کہا: ولید بن مزید شامی نے اوزاعی سے سنا، عمر سے مرسل روایت ہے، اس سے زیادہ نہیں۔ دارقطنی نے کہا: وہ اوزاعی کے ثقہ ساتھیوں میں سے اور ثبت تھے۔ ابن زبر نے کہا: ان کی پیدائش 126 ہجری میں ہے۔',[4,5,6]),
 P('احمد بن ابی حواری نے کہا: میں نے ابو مسہر کو کہتے سنا: اوزاعی نے کہا: ولید بن مزید کی کتابوں کو لازم پکڑو، وہ صحیح ہیں۔ ابو یوسف بن سفر نے کہا: میں نے اوزاعی کو کہتے سنا: ولید بن مزید کی کتابوں سے زیادہ صحیح کوئی کتاب مجھ پر پیش نہیں کی گئی۔',[9,10]),
 P('نسائی نے کہا: اوزاعی میں ولید بن مزید ہمیں ولید بن مسلم سے زیادہ محبوب ہیں، نہ غلطی کرتے ہیں اور نہ تدلیس۔ ابو مسہر نے کہا: ولید بن مزید ثقہ تھے، حافظ نہ تھے مگر ان کی کتابیں صحیح ہیں۔',[11,13]),
 P('احمد بن ابی حواری نے ولید بن مزید کو کہتے سنا: جو شخص حلال میں سے بھی شہوت (نفس کی خواہش) سے کھائے اس کا دل سخت ہو جاتا ہے۔',[12]))
part('وفات',
 P('ان کے بیٹے عباس نے کہا: میرے والد 203 ہجری میں 77 برس کی عمر میں فوت ہوئے (یہ اصم نے ان سے سنا)۔ فسوی نے دحیم سے روایت کیا: ثقہ، 187 ہجری میں فوت ہوئے۔ امام ذہبی نے کہا: پہلا قول زیادہ ثابت ہے (یعنی 203)۔',[14,15,16]))
out=[{'replace':783,'ur':'ولید بن مزید عذری رحمہ اللہ','ar':'الوليد بن مزيد العذري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/724_walid_mazyad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
