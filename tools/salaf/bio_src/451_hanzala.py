#!/usr/bin/env python3
"""Writes tools/salaf/bio/451_hanzala.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1240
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
 P('حنظلہ بن ابی سفیان بن عبدالرحمن بن صفوان بن امیہ بن خلف جمحی، مکی رحمہ اللہ، حافظ۔ انہوں نے طاؤس، قاسم بن محمد، سالم بن عبداللہ، سعید بن مینا، عطاء، نافع اور ایک جماعت سے حدیث بیان کی، اور وہ مکہ میں ائمہ حدیث میں سے تھے۔ ان سے سفیان ثوری، ابن مبارک، یحییٰ قطان، ولید بن مسلم، وکیع، ابن وہب، عبید اللہ بن موسیٰ، اسحاق بن سلیمان، ابو عاصم، مکی بن ابراہیم اور دیگر نے روایت کی۔',[0,1,2,3]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل نے کہا: ثقہ ثقہ۔ یحییٰ بن سعید نے کہا: ثقہ۔ یحییٰ بن معین نے کہا: حنظلہ ثقہ ہیں۔ امام ذہبی نے لکھا: ابن عدی نے «الکامل» میں ان کا ذکر کر کے بے جا سختی کی، انہوں نے کوئی ایسی بات نہ بتائی جس سے سخت گیر شخص بھی ان پر گرفت کرے۔',[4,5,10,6]),
 P('یعقوب بن شیبہ نے علی بن مدینی سے سنا، ان سے پوچھا گیا: حنظلہ کی سالم سے روایت کیسی ہے؟ فرمایا: ایک وادی ہے، اور موسیٰ بن عقبہ کی سالم سے روایت ایک اور وادی، اور زہری کی سالم سے احادیث گویا نافع کی احادیث ہیں۔ ان سے کہا گیا: یہ اس پر دلالت کرتا ہے کہ سالم بہت حدیث والے ہیں؟ فرمایا: ہاں۔',[7,8,9]))
part('وفات',
 P('یحییٰ بن سعید نے کہا: حنظلہ 151 ہجری میں فوت ہوئے۔',[5,15]))
out=[{'replace':501,'ur':'حنظلہ بن ابی سفیان جمحی رحمہ اللہ','ar':'حنظلة بن أبي سفيان الجمحي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/336–338)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/451_hanzala.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
