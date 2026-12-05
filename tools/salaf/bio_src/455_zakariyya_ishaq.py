#!/usr/bin/env python3
"""Writes tools/salaf/bio/455_zakariyya_ishaq.json (Siyar row 1244)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1244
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
 P('زکریا بن اسحاق مکی رحمہ اللہ علمائے حدیث میں سے تھے۔ انہوں نے عطاء بن ابی رباح، عمرو بن دینار، ابو زبیر، یحییٰ بن عبداللہ بن صیفی اور ایک جماعت سے حدیث بیان کی۔',[0,1]),
 P('ان سے ابن مبارک، وکیع، ابو عاصم، ابو عامر عقدی، روح بن عبادہ، عبدالرزاق اور دیگر نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('امام ذہبی نے لکھا: وہ اپنی ذات میں ثقہ اور سچے تھے، مگر ان پر تقدیر (کے مسئلے) کی تہمت لگائی گئی۔',[3]),
 P('ابو حاتم نے کہا: ان میں کوئی حرج نہیں۔',[4]),
 P('یحییٰ بن معین نے کہا: قدری ہیں۔',[5]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات ایک سو پچاس سے کچھ اوپر برسوں میں ہوئی۔ ان کے الفاظ «نیف و خمسین ومائۃ» ہیں، اس سے زیادہ سال کی تعیین انہوں نے نہیں لکھی۔',[6]))
out=[{'replace':505,'ur':'زکریا بن اسحاق مکی رحمہ اللہ','ar':'زكريا بن إسحاق المكي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/340)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/455_zakariyya_ishaq.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
