#!/usr/bin/env python3
"""Writes tools/salaf/bio/204_musa_yasar.json (Siyar row 926)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=926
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
 P('شہرت: موسیٰ بن یسار مخرمی، مولاہم، مدنی رحمہ اللہ۔ وہ «المغازی» کے مصنف (محمد بن اسحاق) کے چچا تھے۔',[0]),
 P('سیر کے متن میں ان کے نام کے ساتھ «م، د، س، ق» کی علامات ہیں، یعنی صحیح مسلم، سنن ابی داؤد، سنن نسائی اور سنن ابن ماجہ میں ان کی روایات ہیں۔',[0]),
 P('امام یحییٰ بن معین نے انہیں ثقہ قرار دیا۔',[3]))
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا ابو ہریرہ رضی اللہ عنہ سے سنا۔',[1]),
 P('ان سے ان کے بھتیجے محمد بن اسحاق، داود بن قیس فراء اور عبد الرحمن بن غسیل نے روایت کی۔',[2]))
part('طبقات ابن سعد میں ان کا ذکر',
 PS('ابن سعد نے محمد بن اسحاق کے والد اسحاق بن یسار کے ذکر کے بعد لکھا: ان کے بھائی موسیٰ بن یسار ہیں؛ ان سے بھی روایت کی گئی ہے، اور انہوں نے سیدنا ابو ہریرہ رضی اللہ عنہ سے روایت کی ہے۔',7,'427'))
part('وفات',
 P('سیر کے اس مقام پر ان کا سن وفات مذکور نہیں؛ ہم نے بھی اسے ذکر نہیں کیا۔',[0]))
out=[{'replace':254,'ur':'موسیٰ بن یسار مخرمی رحمہ اللہ','ar':'موسى بن يسار المخرمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/106–107)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/204_musa_yasar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
