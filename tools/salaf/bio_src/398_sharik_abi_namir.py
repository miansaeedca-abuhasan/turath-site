#!/usr/bin/env python3
"""Writes tools/salaf/bio/398_sharik_abi_namir.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1174
S=segs(row(R));PG=locate(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 6/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
N='ہم اس سند پر حکم نہیں لکھتے۔'
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
part('تعارف',
 P('شریک بن عبداللہ بن ابی نمر مدنی رحمہ اللہ، محدث۔ ان کی روایت بخاری، مسلم، ابو داؤد، نسائی اور ابن ماجہ میں ہے۔',[0]),
 P('انہوں نے سیدنا انس رضی اللہ عنہ، سعید بن مسیب، کریب، عطاء بن یسار اور ایک جماعت سے روایت کی۔ ان سے مالک، سلیمان بن بلال، عبدالعزیز دراوردی، اسماعیل بن جعفر اور ابو ضمرہ لیثی نے روایت کی۔ ان سے بڑوں میں سے سعید مقبری نے بھی صحیح میں روایت کی۔',[1,2,3]))
part('اہل علم کی رائے',
 P('ابن معین اور امام نسائی نے کہا: ان میں کوئی حرج نہیں؛ ایک بار دونوں نے کہا: قوی نہیں۔',[4,5]),
 P('امام ذہبی لکھتے ہیں کہ ابن حزم نے ان کے بارے میں لاعلمی کا مظاہرہ کر کے ان پر وضع کی تہمت لگائی، حالانکہ ابو داؤد نے انہیں ثقہ کہا اور ان سے مالک جیسے لوگوں نے روایت کی؛ اور اس میں شک نہیں کہ وہ یحییٰ بن سعید انصاری کی طرح ثبت نہیں ہیں۔ حدیث اسراء میں ان کی روایت میں کچھ الفاظ ہیں جن پر ان کی متابعت نہیں کی گئی، اور وہ صحیح بخاری میں ہے۔',[6,7,8]))
part('وفات',
 P('ان کی وفات 140 ہجری سے پہلے ہوئی۔',[9]))
out=[{'replace':448,'ur':'شریک بن عبداللہ بن ابی نمر رحمہ اللہ','ar':'شريك بن عبد الله بن أبي نمر رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/159–160)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/398_sharik_abi_namir.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
