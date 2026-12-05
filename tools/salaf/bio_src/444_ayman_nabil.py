#!/usr/bin/env python3
"""Writes tools/salaf/bio/444_ayman_nabil.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1233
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
 P('ایمن بن نابل، ابو عمران حبشی، مکی، نابینا، لمبے قد والے رحمہ اللہ، محدث، صدوق، معمر، سیدنا ابوبکر صدیق رضی اللہ عنہ کے خاندان کے آزاد کردہ، چھوٹے تابعین میں سے۔ انہوں نے قدامہ بن عبداللہ (جنہیں کچھ صحبت کا شرف حاصل تھا)، طاؤس، قاسم بن محمد، ابو الزبیر مکی اور ایک جماعت سے روایت کی۔ ان سے سفیان ثوری، معتمر بن سلیمان، وکیع، ابو داؤد، ابو عاصم، عبدالرزاق اور بہت سے لوگوں نے روایت کی۔',[0,1,2]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین ان کے بارے میں اچھی رائے رکھتے تھے۔ دارقطنی نے کہا: وہ قوی نہیں۔ ابن عدی نے کہا: مجھے امید ہے کہ ان میں کوئی حرج نہیں۔ ابن حبان نے کہا: جب وہ منفرد ہو تو اس سے حجت نہیں لی جاتی۔ امام ذہبی نے کہا: وہ عبادت گزار نیک لوگوں میں سے تھے۔',[3,4,5,6,7]),
 P('امام ذہبی نے یہ بھی لکھا: قدامہ کلابی کا ذکر صرف ایمن کی جہت سے معلوم ہے؛ یعقوب بن محمد کی روایت میں حمید بن کلاب نے اپنے چچا قدامہ کلابی سے سنا کہ انہوں نے نبی صلی اللہ علیہ وسلم کو عرفہ میں خطبہ دیتے دیکھا۔',[8]))
out=[{'replace':494,'ur':'ایمن بن نابل حبشی رحمہ اللہ','ar':'أيمن بن نابل الحبشي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/309–310)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/444_ayman_nabil.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
