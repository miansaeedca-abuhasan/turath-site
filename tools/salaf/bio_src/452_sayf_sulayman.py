#!/usr/bin/env python3
"""Writes tools/salaf/bio/452_sayf_sulayman.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1241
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
 P('سیف بن سلیمان مکی رحمہ اللہ، ثقہ لوگوں میں سے ایک، بنو مخزوم کے آزاد کردہ۔ انہوں نے مجاہد، عمرو بن دینار، عطاء اور قیس بن سعد سے سنا۔ ان سے یحییٰ قطان، ابو عاصم، ابن نمیر، زید بن حباب، ابو نعیم اور دیگر نے روایت کی۔',[0,1,2]))
part('ائمہ کے اقوال',
 P('یحییٰ قطان نے کہا: وہ ہمارے نزدیک ثبت تھے، ان لوگوں میں سے جو سچے اور حفظ والے ہوتے ہیں۔ نسائی نے کہا: ثقہ، ثبت۔',[8,9]),
 P('امام ذہبی نے لکھا: وہ اپنی ذات میں ثقہ ہیں، لیکن یحییٰ بن معین نے ان پر قدر (کی تہمت) لگائی۔ ابن عدی نے «الکامل» میں ان کا ذکر کر کے سختی کی اور ان کی ایک حدیث (قیس بن سعد عن عمرو بن دینار عن ابن عباس مرفوعاً: «آپ صلی اللہ علیہ وسلم نے قسم اور ایک گواہ پر فیصلہ فرمایا») نقل کی؛ عباس نے ابن معین سے اس کے بارے میں پوچھا تو کہا: یہ محفوظ نہیں اور سیف قدری ہے۔',[3,6,7]))
part('وفات',
 P('ابن معین نے کہا: وہ 151 ہجری میں فوت ہوئے، اور ابن سعد نے کہا: 150 ہجری میں۔ ہم ان میں سے کسی ایک قول کو ترجیح نہیں دیتے۔',[4,5]))
out=[{'replace':502,'ur':'سیف بن سلیمان مکی رحمہ اللہ','ar':'سيف بن سليمان المكي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/338–339)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/452_sayf_sulayman.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
