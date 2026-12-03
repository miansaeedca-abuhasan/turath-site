#!/usr/bin/env python3
"""Writes tools/salaf/bio/118_salih_maryam.json (Siyar row 819)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=819
S=segs(row(R));PG=locate(S,25)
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
 P('شہرت: صالح بن ابی مریم ابو الخلیل ضبعی رحمہ اللہ؛ علامت (ع)',[0]),
 P('ولاء: ضبعی قبیلے کے آزاد کردہ؛ بصری',[0]),
 PT('ان کی کنیت ابو الخلیل ہے اور وہ بصرہ کے تھے؛ ان کا نام صالح بن ابی مریم ہے۔',6,'389–392'),
 P('مرتبہ: تابعی؛ ثقہ',[3]),
 P('وفات: سیر میں صرف لکھا ہے کہ وہ سو ہجری کے لگ بھگ تک زندہ رہے؛ کسی سال کی صراحت نہیں۔',[5]))
part('اساتذہ',
 P('انہوں نے سیدنا سفینہ، سیدنا ابو سعید خدری، عبد اللہ بن حارث بن نوفل اور ابو علقمہ رضی اللہ عنہم سے روایت کی۔',[1]),
 PT('امام ذہبی نے تاریخ الاسلام میں مزید لکھا کہ ان کے اساتذہ میں ابو علقمہ ہاشمی اور ایک جماعت ہے۔',6,'389–392'),
 P('انہوں نے سیدنا ابو قتادہ انصاری اور سیدنا ابو موسیٰ اشعری رضی اللہ عنہما سے مرسل روایت کی۔',[4]),
 PT('امام ذہبی نے تاریخ الاسلام میں یہ بھی لکھا کہ انہوں نے ابو سعید رضی اللہ عنہ سے بھی ارسال کیا ہے۔',6,'389–392'))
part('شاگرد',
 P('ان سے روایت کرنے والوں میں مجاہد، عطاء، قتادہ، ایوب، ابو زبیر اور منصور بن معتمر ہیں۔',[2]),
 PT('امام ذہبی نے لکھا: مجاہد اور عطاء ان سے عمر میں بڑے تھے، اور ایوب سختیانی اور ابو زبیر مکی بھی ان کے شاگرد ہیں۔',6,'389–392'))
part('ثقاہت اور جرح و تعدیل',
 P('امام یحییٰ بن معین اور امام نسائی نے انہیں ثقہ قرار دیا۔',[3]),
 PS('ابن سعد نے لکھا: ابو الخلیل کا نام صالح بن ابی مریم ہے اور وہ ثقہ تھے۔',9,'236'),
 PT('امام ذہبی نے تاریخ الاسلام میں بھی ابن معین اور نسائی کی توثیق نقل کی۔',6,'389–392'))
part('کتب میں ان کی روایت',
 P('علامت (ع) کا مطلب ہے کہ ان سے روایت صحیح بخاری، صحیح مسلم اور سنن اربعہ سب میں آئی ہے۔',[0]),
 PS('ابن سعد نے ان کی تفصیلی سیرت نہیں لکھی؛ صرف نام اور ثقاہت کا ذکر کیا ہے۔',9,'236'))
out=[{'replace':168,'ur':'صالح بن ابی مریم ضبعی رحمہ اللہ','ar':'صالح بن أبي مريم الضبعي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/479)'},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/118_salih_maryam.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
