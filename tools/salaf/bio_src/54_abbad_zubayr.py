#!/usr/bin/env python3
"""Writes tools/salaf/bio/54_abbad_zubayr.json (Siyar row 729)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=729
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
IS='405'
part('شخصیت کا خلاصہ',
 P('شہرت: عباد بن عبداللہ بن زبیر بن عوام اسدی',[0]),
 P('کنیت: ابو یحییٰ',[0]),
 P('نسبت: قرشی، اسدی',[0]),
 P('منصب: قاضی؛ امام ذہبی نے انہیں «الامام الکبیر، القاضی» کہا',[0,1]),
 P('درجہ: تابعی؛ ان کے والد سیدنا عبداللہ بن زبیر رضی اللہ عنہما اور دادی سیدہ اسماء رضی اللہ عنہا ہیں',[3]),
 P('وفات: امام ذہبی کو ان کی وفات کا سال نہیں ملا',[5]))
part('تعارف',
 P('عباد بن عبداللہ بن زبیر بن عوام اسدی قرشی رحمہ اللہ کی کنیت ابو یحییٰ ہے۔ امام ذہبی نے انہیں «الامام الکبیر، القاضی» کہا۔',[0]),
 P('امام ذہبی نے لکھا: وہ اپنے والد امیر المومنین (سیدنا عبداللہ بن زبیر رضی اللہ عنہما) کے نزدیک بڑے مرتبے والے تھے، اس لیے انہوں نے انہیں قضاء وغیرہ پر مقرر کیا؛ اور لوگ گمان کرتے تھے کہ ان کے والد نے خلافت کے لیے ان کو وصیت (عہد) کی تھی۔',[1,2]))
part('نسب اور اولاد',
 PS('ابن سعد نے ان کا نسب یوں لکھا: عباد بن عبداللہ بن زبیر بن عوام بن خویلد بن اسد بن عبدالعزیٰ بن قصی؛ ان کی والدہ منظور بن زبان بن سیار کی بیٹی تھیں؛ ان کی اولاد میں محمد اور صالح (والدہ ام شیبہ بنت عبداللہ بن حکیم بن حزام) اور یحییٰ بن عباد (والدہ عائشہ بنت عبدالرحمن بن حارث بن ہشام) ہیں۔',7,IS))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے اپنے والد، اپنی دادی سیدہ اسماء، اور اپنے والد کی خالہ سیدہ عائشہ رضی اللہ عنہن سے روایت کی۔',[3]),
 P('ان سے ان کے بیٹے یحییٰ، ان کے چچا زاد ہشام بن عروہ، ابن ابی ملیکہ، ان کے بھتیجے عبدالواحد بن حمزہ، ان کے چچا زاد محمد بن جعفر بن زبیر اور دوسروں نے روایت کی۔',[4]))
part('اہل علم کے اقوال',
 PS('ابن سعد نے لکھا: وہ ثقہ تھے اور بہت حدیثیں بیان کرنے والے۔',7,IS),
 P('امام ذہبی نے لکھا کہ کتاب «النسب» میں ان کا اچھا تذکرہ ہے، مگر انہیں ان کی وفات کا سال نہیں ملا۔',[5]))
out=[{'replace':105,'ur':'عباد بن عبد اللہ بن زبیر رحمہ اللہ','ar':'عباد بن عبد الله بن الزبير رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/54_abbad_zubayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
