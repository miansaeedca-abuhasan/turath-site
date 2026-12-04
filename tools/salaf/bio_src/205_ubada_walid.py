#!/usr/bin/env python3
"""Writes tools/salaf/bio/205_ubada_walid.json (Siyar row 927)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=927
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
 P('شہرت: عبادہ بن ولید بن عبادہ بن صامت انصاری رحمہ اللہ، کنیت ابو صامت، فقیہ۔',[0]),
 P('امام ذہبی نے لکھا: وہ مدنی ہیں، حجت ہیں، اور یحییٰ کے بھائی ہیں۔ سیر کے متن میں «خ، م» کی علامات ہیں، یعنی صحیح بخاری اور صحیح مسلم میں ان کی روایات ہیں۔',[0,1]),
 P('امام ابو زرعہ نے انہیں ثقہ قرار دیا۔',[4]))
part('اساتذہ اور شاگرد',
 P('وہ اپنے دادا (سیدنا عبادہ بن صامت رضی اللہ عنہ)، سیدنا ابو ایوب انصاری رضی اللہ عنہ، سیدہ عائشہ رضی اللہ عنہا اور ایک جماعت سے روایت کرتے تھے۔',[2]),
 P('ان سے ابو حزرہ یعقوب بن مجاہد، یحییٰ بن سعید، عبید اللہ بن عمر اور ابن اسحاق نے روایت کی۔',[3]))
part('خاندان',
 PS('ابن سعد نے سیدنا عبادہ بن صامت رضی اللہ عنہ کی اولاد میں ولید (ان کی والدہ جمیلہ بنت ابی صعصعہ) اور محمد (ان کی والدہ ام حرام بنت ملحان) کا ذکر کیا ہے۔',3,'506'),
 PS('ابن سعد نے واقدی کے واسطے سے ابو حزرہ یعقوب بن مجاہد کی روایت نقل کی جو عبادہ بن ولید نے اپنے والد (ولید) سے بیان کی: سیدنا عبادہ بن صامت رضی اللہ عنہ لمبے قد، بھاری جسم اور خوبصورت تھے، رملہ (شام) میں 34 ہجری میں 72 برس کی عمر میں فوت ہوئے، اور ان کی نسل چلی۔ ('+N+')',3,'506'))
part('وفات',
 P('سیر کے اس مقام پر ان کا سن وفات مذکور نہیں؛ ہم نے بھی اسے ذکر نہیں کیا۔',[0]))
out=[{'replace':255,'ur':'عبادہ بن ولید بن عبادہ بن صامت رحمہ اللہ','ar':'عبادة بن الوليد بن عبادة بن الصامت رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/107)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/205_ubada_walid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
