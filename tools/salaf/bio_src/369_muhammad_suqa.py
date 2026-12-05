#!/usr/bin/env python3
"""Writes tools/salaf/bio/369_muhammad_suqa.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1145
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
 P('محمد بن سوقہ، ابو بکر غنوی کوفی رحمہ اللہ۔ امام ذہبی نے انہیں امام، عابد، حجت اور ابو بکر غنوی کوفی لکھا ہے۔ انہوں نے انس بن مالک، سعید بن جبیر، ابراہیم نخعی، ابو صالح سمان، منذر ثوری اور ایک جماعت سے روایت کی۔',[0,1,2]),
 P('ان سے سفیان ثوری، ابو معاویہ، عبدالرحمن بن محمد محاربی، ابن عیینہ، علی بن عاصم، یعلیٰ بن عبید اور دوسروں نے روایت کی۔',[3]))
part('عبادت اور سخاوت',
 P('کہا جاتا ہے کہ انہوں نے بھلائی کے کاموں میں ایک لاکھ درہم خرچ کیے۔ سفیان بن عیینہ نے کہا: محمد بن سوقہ اللہ تعالیٰ کی نافرمانی اچھی طرح کرنا جانتے ہی نہیں تھے۔ نسائی نے کہا: ثقہ، پسندیدہ۔',[4,5,6]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 140 ہجری سے کچھ اوپر ہوئی۔ ہم اس سے آگے کوئی سال نہیں لکھتے۔',[7]))
out=[{'replace':419,'ur':'محمد بن سوقہ غنوی رحمہ اللہ','ar':'محمد بن سوقة الغنوي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/134–135)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/369_muhammad_suqa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
