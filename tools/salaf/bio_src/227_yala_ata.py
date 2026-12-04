#!/usr/bin/env python3
"""Writes tools/salaf/bio/227_yala_ata.json (Siyar row 961)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=961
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
 P('شہرت: یعلیٰ بن عطاء عامری، طائفی، جو واسط میں رہائش پذیر ہوئے۔ امام ذہبی نے انہیں شیخ اور ثقہ لکھا۔ سیر کے متن میں ان کے نام کے ساتھ «م، 4» کی علامت ہے، یعنی مسلم اور چاروں سنن میں ان کی روایات ہیں۔',[0]))
part('اساتذہ اور شاگرد',
 P('وہ اپنے والد، وکیع بن عدس، عمارہ بن حدید، عمرو بن شرید اور بہت سے لوگوں سے روایت کرتے ہیں۔',[1]),
 P('ان سے شعبہ، حماد بن سلمہ، ابو عوانہ، شریک اور ہشیم نے روایت کی۔',[2]))
part('علماء کا قول اور وفات',
 P('احمد بن حنبل نے انہیں ثقہ قرار دیا۔',[3]),
 P('ان کی وفات 120 ہجری میں ہوئی۔',[4]))
out=[{'replace':277,'ur':'یعلیٰ بن عطاء عامری رحمہ اللہ','ar':'يعلى بن عطاء العامري رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/201)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/227_yala_ata.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
