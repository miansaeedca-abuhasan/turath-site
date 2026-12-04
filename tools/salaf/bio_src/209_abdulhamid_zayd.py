#!/usr/bin/env python3
"""Writes tools/salaf/bio/209_abdulhamid_zayd.json (Siyar row 936)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=936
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
 P('شہرت: عبد الحمید بن عبد الرحمن بن زید بن خطاب، عدوی، خطابی، مدنی؛ کنیت ابو عمر؛ لقب «اعرج» (لنگڑے)۔ امام ذہبی نے انہیں یوں بیان کیا: امام، ثقہ، عادل امیر۔ سیر کے متن میں ان کے نام کے ساتھ «ع» کی علامت ہے، یعنی چھ کتابوں میں ان کی روایات ہیں۔',[0]),
 P('ان کے دو بھائی تھے: اسید اور عبد العزیز۔',[1]),
 P('وہ عمر بن عبد العزیز رحمہ اللہ کی طرف سے کوفہ کے امیر مقرر ہوئے۔',[2]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عباس، محمد بن سعد، مسلم بن یسار اور مقسم سے روایت کی۔',[3]),
 P('ان سے روایت کرنے والوں میں ان کے دونوں بیٹے عمر اور زید، زہری، زید بن ابی انیسہ اور ایک جماعت ہے؛ ان سے روایت کرنے والوں میں سب سے آخری عبد الرحمن بن یزید بن جابر ہیں۔',[4,5]))
part('علماء کے اقوال اور حالات',
 P('ابن خراش اور ان کے علاوہ بعض اہل علم نے انہیں ثقہ قرار دیا۔',[6]),
 P('مدائنی نے یعقوب بن زید سے روایت کیا: عمر بن عبد العزیز نے کوفہ پر اپنے عامل عبد الحمید کو دس ہزار (درہم) کا عطیہ دیا۔ ('+N+')',[7]),
 P('امام ذہبی نے لکھا: عبد الحمید خطابی کی وفات حران میں دس سے زائد اور سو (ہجری) کے سال میں ہوئی؛ اور ان کی روایت تھوڑی تھی مگر مرتبہ بڑا تھا۔ امام ذہبی نے سال کی تعیین نہیں کی، ہم بھی نہیں کرتے۔',[8,9]))
out=[{'replace':259,'ur':'عبد الحمید بن عبد الرحمٰن بن زید بن خطاب رحمہ اللہ','ar':'عبد الحميد بن عبد الرحمن بن زيد بن الخطاب رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/149)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/209_abdulhamid_zayd.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
