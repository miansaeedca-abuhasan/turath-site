#!/usr/bin/env python3
"""Writes tools/salaf/bio/232_alqama_marthad.json (Siyar row 966)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=966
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
 P('شہرت: علقمہ بن مرثد، کنیت ابو حارث، حضرمی، کوفی۔ امام ذہبی نے انہیں امام، فقیہ اور حجت لکھا۔ سیر کے متن میں ان کے نام کے ساتھ «ع» کی علامت ہے، یعنی چھ کتابوں میں ان کی روایات ہیں۔',[0]),
 P('امام ذہبی نے لکھا: ان کا شمار چھوٹے تابعین میں ہوتا ہے، لیکن ان کی وفات جلد ہو گئی۔',[2]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو عبد الرحمٰن سلمی، طارق بن شہاب، عبد الرحمٰن بن ابی لیلیٰ، سعد بن عبیدہ اور ان جیسے دوسرے لوگوں سے روایت کی۔',[1]),
 P('ان سے غیلان بن جامع، ابو حنیفہ، اوزاعی، شعبہ، سفیان ثوری، مسعر بن کدام، مسعودی اور دوسروں نے روایت کی۔',[3]))
part('علماء کا قول اور وفات',
 P('امام احمد بن حنبل نے کہا: وہ حدیث میں پختہ ہیں۔',[4]),
 P('امام ذہبی نے لکھا: ان کی وفات 120 ہجری میں ہوئی۔',[5]))
out=[{'replace':282,'ur':'علقمہ بن مرثد حضرمی رحمہ اللہ','ar':'علقمة بن مرثد الحضرمي رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/206)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/232_alqama_marthad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
