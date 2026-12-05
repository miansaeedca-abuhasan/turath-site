#!/usr/bin/env python3
"""Writes tools/salaf/bio/407_abu_malik_ashjai.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1186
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
 P('ابو مالک اشجعی، سعد بن طارق بن اشیم رحمہ اللہ، کوفی، صدوق۔ ان کی روایت مسلم اور سنن اربعہ میں ہے۔ انہوں نے اپنے والد، سیدنا عبداللہ بن ابی اوفیٰ رضی اللہ عنہما، انس بن مالک، موسیٰ بن طلحہ، ابو حازم اشجعی اور ربعی بن حراش سے روایت کی۔ ان سے ثوری، ابو عوانہ، حفص بن غیاث، خلف بن خلیفہ، ابو معاویہ، یزید بن ہارون، عبیدہ بن حمید اور دیگر نے روایت کی۔',[0,1,2]))
part('اہل علم کی رائے',
 P('امام نسائی نے کہا: ان میں کوئی حرج نہیں۔ امام احمد اور یحییٰ نے کہا: ثقہ ہیں۔ ابو حاتم نے کہا: صالح الحدیث ہیں، ان کی حدیث لکھی جاتی ہے۔ عقیلی نے کہا: قنوت کے بارے میں ان کی حدیث میں ان کی متابعت نہیں کی جاتی۔',[3,4,5,6]))
out=[{'replace':457,'ur':'ابو مالک اشجعی رحمہ اللہ','ar':'أبو مالك الأشجعي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/184–185)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/407_abu_malik_ashjai.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
