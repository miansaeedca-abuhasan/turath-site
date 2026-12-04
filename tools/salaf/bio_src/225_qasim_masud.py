#!/usr/bin/env python3
"""Writes tools/salaf/bio/225_qasim_masud.json (Siyar row 958)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=958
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
 P('شہرت: قاسم بن عبد الرحمٰن بن عبد اللہ بن مسعود ہذلی، کنیت ابو عبد الرحمٰن، کوفی؛ وہ صحابی رسول سیدنا عبد اللہ بن مسعود رضی اللہ عنہ کے پوتے ہیں۔ امام ذہبی نے انہیں امام، مجتہد اور کوفہ کے قاضی لکھا۔ وہ فقیہ قاسم بن معن کے چچا ہیں۔ سیر کے متن میں ان کے نام کے ساتھ «ح، 4» کی علامت ہے، یعنی چاروں سنن اور ایک اور ماخذ میں ان کی روایات ہیں۔',[0]),
 P('ان کی ولادت معاویہ رضی اللہ عنہ کی خلافت کے ابتدائی دور میں ہوئی۔',[1]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے والد، عبد اللہ بن عمر رضی اللہ عنہما، جابر بن سمرہ رضی اللہ عنہ، مسروق اور ایک جماعت سے روایت کی۔',[2]),
 P('ان سے اعمش، محمد بن عبد الرحمٰن بن ابی لیلیٰ، مسعودی، مسعر بن کدام اور دوسروں نے روایت کی۔',[3]))
part('علماء کے اقوال',
 P('یحییٰ بن معین اور دوسروں نے انہیں ثقہ قرار دیا۔ ابن مدینی نے کہا: انہوں نے ابن عمر رضی اللہ عنہما سے ملاقات نہیں کی۔',[4,5]),
 P('اعمش نے کہا: میں ان کے پاس بیٹھا کرتا تھا جبکہ وہ قاضی تھے۔',[6]),
 P('محارب بن دثار نے کہا: ہم بیت المقدس تک ان کے ساتھ رہے تو وہ نماز کی کثرت، طویل خاموشی اور سخاوت میں ہم سے بڑھ گئے۔ امام ذہبی نے کہا: وہ قضاء پر کوئی وظیفہ نہیں لیتے تھے، وہ اپنے مال میں کفایت پر تھے۔ '+N,[7,8]),
 P('ابن عیینہ نے کہا: میں نے مسعر سے پوچھا: آپ نے حدیث میں سب سے زیادہ احتیاط کرنے والا کسے دیکھا؟ انہوں نے کہا: قاسم بن عبد الرحمٰن کو۔ '+N,[9]))
part('وفات',
 P('ابن قانع نے کہا: وہ 116 ہجری میں فوت ہوئے۔',[10]))
out=[{'replace':275,'ur':'قاسم بن عبدالرحمن بن عبداللہ بن مسعود رحمہ اللہ','ar':'القاسم بن عبد الرحمن بن عبد الله بن مسعود رحمه الله (ت ١١٦هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/195–196)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/225_qasim_masud.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
