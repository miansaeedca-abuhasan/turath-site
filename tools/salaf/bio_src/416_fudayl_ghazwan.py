#!/usr/bin/env python3
"""Writes tools/salaf/bio/416_fudayl_ghazwan.json (Siyar row 1195)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1195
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
 P('فضیل بن غزوان بن جریر ضبی، ابو محمد کوفی رحمہ اللہ، امام، محدث اور ثقہ۔ انہوں نے ابو حازم اشجعی، ابو زرعہ بجلی، عکرمہ، سالم بن عبداللہ اور دیگر سے روایت کی۔ ان سے ان کے بیٹے محمد بن فضیل، جریر بن عبدالحمید، عبداللہ بن مبارک، اسحاق ازرق، ابن نمیر، یحییٰ قطان اور کئی لوگوں نے روایت کی۔',[0,1,2]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل اور دیگر نے انہیں ثقہ قرار دیا۔',[3]))
part('وفات',
 P('ان کی وفات 140 کے بعد کے کسی سال میں ہوئی، ذہبی کے الفاظ ہیں: «بضع و اربعین و مائۃ» (ایک سو چالیس اور کچھ سال)۔ اس سے زیادہ تعیین ہم نہیں کرتے۔',[4]))
out=[{'replace':466,'ur':'فضیل بن غزوان رحمہ اللہ','ar':'فضيل بن غزوان رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/203)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/416_fudayl_ghazwan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
