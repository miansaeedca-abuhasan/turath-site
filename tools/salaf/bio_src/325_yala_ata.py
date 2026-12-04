#!/usr/bin/env python3
"""Writes tools/salaf/bio/325_yala_ata.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1086
S=segs(row(R));PG=locate(S,60)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 5/%s}}'%(a if a==b else '%d–%d'%(a,b))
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

part('شخصیت کا خلاصہ',
 P('یعلیٰ بن عطاء طائفی رحمہ اللہ؛ ان کے نام کے ساتھ مسلم اور چاروں سنن کی علامتیں ہیں، وہ واسط میں آ بسے۔ وہ سیدنا عبد اللہ بن عمرو بن عاص رضی اللہ عنہما کے آزاد کردہ غلاموں میں سے تھے۔',[0,3])),
part('اساتذہ اور شاگرد',
 P('انہوں نے اوس بن ابی اوس، عمارہ بن حدید، وکیع بن عدس اور ایک جماعت سے روایت کی۔ ان سے شعبہ، ابو عوانہ، ثوری، حماد بن سلمہ، ہشیم اور دوسروں نے روایت کی۔',[1,2])),
part('علماء کے اقوال اور وفات',
 P('ابن معین نے انہیں ثقہ قرار دیا اور ابو حاتم نے کہا: صالح الحدیث۔',[4,5]),
 P('امام بخاری نے کہا: وہ 120 ہجری میں فوت ہوئے۔',[6]))
out=[{'replace':375,'ur':'یعلیٰ بن عطاء طائفی رحمہ اللہ','ar':'يعلى بن عطاء الطائفي رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/452)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/325_yala_ata.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
