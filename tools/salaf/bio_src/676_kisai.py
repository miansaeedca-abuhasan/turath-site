#!/usr/bin/env python3
"""Writes tools/salaf/bio/676_kisai.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1626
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
 P('شہرت: ابو الحسن علی بن حمزہ بن عبد اللہ اسدی (بالولاء) کوفی، جو «کسائی» کے لقب سے معروف ہیں رحمہ اللہ؛ امام، قراءت اور عربی کے شیخ۔ لقب اس لیے پڑا کہ انہوں نے ایک چادر (کساء) میں احرام باندھا تھا۔',[0,14]),
 P('انہوں نے ابن ابی لیلیٰ پر اور حمزہ پر قراءت پڑھی، عیسیٰ بن عمر مقرئ پر بھی پڑھی، اور جعفر صادق، اعمش، سلیمان بن ارقم اور دوسروں سے حدیث روایت کی۔ نحو میں خلیل کی صحبت میں رہے اور عربیت کے لیے حجاز کے بادیہ میں سفر کیا۔',[1,2,3,5]),
 P('انہوں نے ایک قراءت اختیار کی جو مشہور ہوئی اور سات قراءتوں میں سے ایک بنی۔ ان کی تصانیف میں «معانی القرآن»، قراءات پر کتاب اور «النوادر الکبیر» ہیں۔',[4,13]),
 P('ان سے قراءت پڑھنے والوں میں ابو عمر دوری، ابو الحارث لیث، نصیر بن یوسف رازی، قتیبہ بن مہران اصبہانی، احمد بن ابی سریج اور دوسرے ہیں؛ ان سے فراء، ابو عبید اور خلف بزار نے نقل کیا۔',[11,12]))
part('اہل علم کے اقوال',
 P('امام شافعی نے کہا: جو شخص نحو میں گہرائی چاہے وہ کسائی کا محتاج ہے۔',[7]),
 P('ابن الانباری نے کہا: ان میں یہ جمع تھا کہ وہ نحو کے سب سے بڑے عالم، غریب (الفاظ) میں یکتا اور علم قرآن میں بے مثال تھے۔',[8]),
 P('امام ذہبی نے کہا: ہارون الرشید کے ہاں ان کا بلند مقام تھا؛ انہوں نے اس کے بیٹے امین کو ادب سکھایا اور مال و جاہ پایا۔',[19]))
part('وفات',
 P('امام ذہبی نے کہا: وہ رشید کے ساتھ گئے اور ریّ کے ایک گاؤں ارنبویہ میں 189 ہجری میں 70 سال کی عمر میں فوت ہوئے؛ وفات کی تاریخ کے بارے میں اقوال ہیں اور یہی سب سے صحیح ہے۔',[20,21]))
out=[{'replace':732,'ur':'کسائی علی بن حمزہ رحمہ اللہ','ar':'الكسائي علي بن حمزة رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/676_kisai.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
