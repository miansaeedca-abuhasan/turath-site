#!/usr/bin/env python3
"""Writes tools/salaf/bio/231_jami_shaddad.json (Siyar row 965)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=965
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
 P('شہرت: جامع بن شداد، کنیت ابو صخرہ محاربی۔ امام ذہبی نے انہیں امام، حجت اور کوفہ کے علماء میں سے ایک لکھا۔ سیر کے متن میں ان کے نام کے ساتھ «ع» کی علامت ہے، یعنی چھ کتابوں میں ان کی روایات ہیں۔',[0]),
 P('امام ذہبی نے لکھا: وہ اعمش کے ہم عصروں میں سے ہیں، اور میں نے انہیں اس لیے پہلے ذکر کیا کہ ان کی وفات پہلے ہو گئی۔',[4]))
part('اساتذہ اور شاگرد',
 P('انہوں نے صفوان بن محرز، حمران بن ابان، ابو بردہ بن ابی موسیٰ اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے اعمش، مسعر، شعبہ، سفیان، شریک اور دوسروں نے روایت کی۔ ابو حاتم اور دوسروں نے انہیں ثقہ قرار دیا۔',[2,3]))
part('وفات',
 P('ان کی وفات 118 ہجری میں ہوئی۔',[5]))
out=[{'replace':281,'ur':'جامع بن شداد ابو صخرہ محاربی رحمہ اللہ','ar':'جامع بن شداد أبو صخرة المحاربي رحمه الله (ت ١١٨هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/205–206)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/231_jami_shaddad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
