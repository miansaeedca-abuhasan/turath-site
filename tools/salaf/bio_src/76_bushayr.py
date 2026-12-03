#!/usr/bin/env python3
"""Writes tools/salaf/bio/76_bushayr.json (Siyar row 770)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=770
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
 P('شہرت: بشیر بن کعب بن ابی (ابی بن کعب) حمیری عدوی',[0]),
 P('کنیت: ابو ایوب',[0]),
 P('نسبت: حمیری، عدوی، بصری',[0]),
 P('درجہ: تابعی، مخضرم، فقیہ، عابد',[0]),
 PS('ابن سعد: ثقہ',9,'222'),
 P('رمز: صحیح بخاری وغیرہ چاروں سنن کے راوی',[0]))
part('تعارف',
 P('امام ذہبی نے لکھا: بشیر بن کعب بن ابی، ابو ایوب حمیری عدوی بصری، فقیہ، عبادت گزار اور مخضرمین میں سے تھے۔',[0]),
 P('امام ذہبی نے لکھا: وہ قراء اور زاہدوں میں سے ایک تھے۔',[5]),
 PS('ابن سعد نے لکھا: بشیر بن کعب عدوی ثقہ تھے، ان شاء اللہ۔',9,'222'))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے ابو ذر، ابو الدرداء اور ابو ہریرہ رضی اللہ عنہم سے روایت کی۔',[2]),
 P('امام ذہبی نے لکھا: ان سے عبد اللہ بن بریدہ، طلق بن حبیب، قتادہ، علاء بن زیاد، ثابت بنانی اور دوسروں نے روایت کی۔',[3]))
part('عہدہ',
 P('امام ذہبی نے لکھا: کہا جاتا ہے (قیل) کہ ابو عبیدہ بن جراح رضی اللہ عنہ نے انہیں بعض امور (مصالح) پر عامل مقرر کیا تھا۔ (امام ذہبی نے اس پر کوئی سند یا حکم نہیں لکھا، ہم بھی حکم نہیں لکھتے۔)',[1]))
part('علماء کی رائے',
 P('امام ذہبی نے لکھا: امام نسائی وغیرہ نے ان کو ثقہ کہا۔',[4]),
 PS('ابن سعد نے لکھا: وکان ثقۃ ان شاء اللہ۔',9,'222'))
part('وفات اور مزید معلومات',
 PT('امام ذہبی نے تاریخ الاسلام میں ان کا یہی مختصر حال لکھا ہے (ابو ایوب حمیری عدوی بصری، قراء و زاہدین میں سے، نسائی نے ثقہ کہا)۔',6,'45–47'),
 P('ہم نے جن کتابوں کو پڑھا ان میں ان کی وفات کا سال نہیں ملا، اس لیے کوئی سال نہیں لکھا۔',[0]))
out=[{'replace':126,'ur':'بُشیر بن کعب عدوی رحمہ اللہ','ar':'بشير بن كعب العدوي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/76_bushayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
