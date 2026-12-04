#!/usr/bin/env python3
"""Writes tools/salaf/bio/336_saad_saeed_ansari.json (Siyar row 1097)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1100
S=segs(row(R));PG=locate(S,40)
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
 P('سعد بن سعید انصاری رحمہ اللہ، امام یحییٰ بن سعید اور عبد ربہ بن سعید کے بھائی۔ ان کے نام کے ساتھ ’’م، 4‘‘ کی علامت ہے، یعنی امام مسلم اور چاروں سنن کے مؤلفین نے ان سے روایت لی۔ امام ذہبی نے انہیں ثقات میں سے ایک لکھا ہے۔',[0]),
 PS('ابن سعد کے مطابق ان کی والدہ ام ولد تھیں، یہی یحییٰ بن سعید کی بھی والدہ ہیں۔ ان کی اولاد میں سعید، قیس، محمد اور امامہ کا ذکر ہے؛ ان کی والدہ حبیبہ بنت محمد بن محمود بن عبداللہ بن محمد بن مسلمہ تھیں۔',7,'519'))
part('اساتذہ اور شاگرد',
 P('وہ سیدنا انس بن مالک اور سائب بن یزید سے روایت کرتے ہیں۔',[1]),
 P('ان سے شعبہ، ابن مبارک اور ایک جماعت نے روایت کی۔',[2]),
 PS('ابن سعد کے مطابق ان سے ابو معاویہ ضریر اور عبداللہ بن نمیر نے بھی روایت کی۔',7,'519'))
part('علماء کے اقوال',
 P('امام نسائی نے ان کے بارے میں کہا: وہ قوی نہیں ہیں۔ امام ذہبی نے اس پر کوئی تبصرہ نہیں لکھا۔',[3]),
 PS('ابن سعد نے کہا: وہ ثقہ تھے، اپنے بھائی (یحییٰ) سے کم حدیث والے۔',7,'519'))
part('وفات',
 PS('ابن سعد نے ان کی وفات سن 141 ہجری میں لکھی ہے۔ امام ذہبی کی عبارت میں ان کا سال وفات نہیں ملتا۔',7,'519'))
out=[{'replace':386,'ur':'سعد بن سعید انصاری رحمہ اللہ','ar':'سعد بن سعيد الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/482)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/336_saad_saeed_ansari.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
