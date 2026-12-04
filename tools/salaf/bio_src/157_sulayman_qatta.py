#!/usr/bin/env python3
"""Writes tools/salaf/bio/157_sulayman_qatta.json (Siyar row 873)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=873
S=segs(row(R));PG=locate(S,25)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 4/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
SY='{{سیر اعلام النبلاء، امام ذہبی، 4/596–597}}'
def Q(t): return t.rstrip()+SY
part('شخصیت کا خلاصہ',
 Q('شہرت: سلیمان بن قتہ تیمی بصری رحمہ اللہ، آزاد کردہ غلام؛ امام ذہبی نے انہیں قاری اور اپنے وقت کے بڑے شعراء میں سے لکھا۔ «قتہ» ان کی ماں کا نام ہے۔'),
 PT('تاریخ الاسلام میں امام ذہبی نے انہیں بنو تیم کے آزاد کردہ غلام بصری لکھا اور وہی باتیں دہرائیں: انہوں نے سیدنا ابن عباس رضی اللہ عنہما پر قرآن مکمل سنایا، اور وہ اپنے وقت کے بڑے شعراء میں سے تھے۔',7,'98–101'))
part('اساتذہ اور شاگرد',
 Q('امام ذہبی نے لکھا: انہوں نے ایک ختمہ سیدنا ابن عباس رضی اللہ عنہما کو سنایا؛ اور سیدنا معاویہ اور سیدنا عمرو بن عاص رضی اللہ عنہما سے سنا۔'),
 Q('ان پر عاصم جحدری نے قراءت پڑھی؛ اور ان سے موسیٰ بن ابی عائشہ، حمید طویل اور ابان بن ابی عیاش نے حدیث روایت کی۔'),
 PT('تاریخ الاسلام میں امام ذہبی نے لکھا: انہوں نے سیدنا ابن عباس رضی اللہ عنہما پر قرآن سنایا اور ان سے، سیدنا معاویہ اور سیدنا عمرو بن عاص رضی اللہ عنہم سے سنا۔',7,'98–101'))
part('علماء کے اقوال',
 Q('امام ذہبی نے لکھا: امام یحییٰ بن معین نے ان کی توثیق کی۔'),
 PT('تاریخ الاسلام میں امام ذہبی نے بھی یہی لکھا کہ یحییٰ بن معین نے ان کی توثیق کی ہے۔',7,'98–101'))
part('ایک روایت',
 PT('تاریخ الاسلام میں حمید طویل نے سلیمان بن قتہ سے روایت کیا: عمر بن عبید اللہ بن معمر تیمی نے مجھے پانچ سو دینار دے کر قاسم کے پاس بھیجا تو انہوں نے لینے سے انکار کیا۔ ہم اس سند پر حکم نہیں لکھتے۔',7,'219–220'))
part('وفات',
 Q('سیر اعلام النبلاء اور تاریخ الاسلام میں سلیمان بن قتہ کی وفات کا کوئی سال نہیں ملا؛ ہم کوئی سال نہیں لکھتے۔'))
out=[{'replace':207,'ur':'سلیمان بن قتہ تیمی رحمہ اللہ','ar':'سليمان بن قتة التيمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/596–597)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/157_sulayman_qatta.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
