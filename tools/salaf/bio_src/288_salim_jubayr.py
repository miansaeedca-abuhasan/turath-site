#!/usr/bin/env python3
"""Writes tools/salaf/bio/288_salim_jubayr.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1028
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
 P('ابو یونس سلیم بن جبیر رحمہ اللہ ابو ہریرہ رضی اللہ عنہ کے آزاد کردہ غلام (مولیٰ) تھے؛ ان کے نام کے ساتھ صحیح مسلم، سنن ابی داود اور جامع ترمذی کی علامات «م، د، ت» ہیں۔',[0]),
 P('انہوں نے اپنے مولیٰ ابو ہریرہ، ابو اسید ساعدی اور ابو سعید خدری رضی اللہ عنہم سے حدیث بیان کی؛ اور ان سے عمرو بن حارث، حیوہ بن شریح، لیث اور ابن لہیعہ نے روایت کی۔',[1,2])),
part('ائمہ کا قول اور خاندانی حالات',
 P('امام نسائی نے انہیں ثقہ قرار دیا۔',[3]),
 P('امام ذہبی لکھتے ہیں کہ ان کے والد ابو ہریرہ رضی اللہ عنہ کے مکاتب تھے (جس نے آزادی کے لیے مال ادا کرنے کا معاہدہ کیا ہو)، وہ ادائیگی سے عاجز رہ گئے تو ابو ہریرہ رضی اللہ عنہ نے انہیں پھر غلامی کی طرف لوٹا دیا۔ بعد میں ابو ہریرہ رضی اللہ عنہ انہیں مسلمہ بن مخلد کے پاس لائے اور ان کے ساتھ ان کا بیٹا ابو یونس بھی تھا؛ مسلمہ نے دونوں کی سفارش کی تو ابو ہریرہ رضی اللہ عنہ نے دونوں کو آزاد کر دیا، پھر وہ دونوں مصر میں سکونت پذیر ہوئے۔',[3])),
part('وفات',
 P('امام ذہبی لکھتے ہیں: ابو یونس کی وفات 123 ہجری میں ہوئی۔',[4]))

out=[{'replace':338,'ur':'ابو یونس سلیم بن جبیر رحمہ اللہ','ar':'أبو يونس سليم بن جبير رحمه الله (ت ١٢٣هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/300)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/288_salim_jubayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
