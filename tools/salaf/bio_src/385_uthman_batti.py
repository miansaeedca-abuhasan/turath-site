#!/usr/bin/env python3
"""Writes tools/salaf/bio/385_uthman_batti.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1161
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
 P('عثمان بتی، ابو عمرو رحمہ اللہ، بصرہ کے فقیہ، «بتوت» (ایک قسم کے کپڑے) بیچنے والے۔ ان کے والد کا نام مسلم تھا، ایک قول ہے اسلم، اور ایک قول ہے سلیمان۔ ان کی اصل کوفہ سے ہے۔ ان کی روایت سنن اربعہ میں ہے۔',[0,1,2]),
 P('انہوں نے سیدنا انس بن مالک رضی اللہ عنہ، شعبی، عبدالحمید بن سلمہ اور حسن سے روایت کی۔ ان سے شعبہ، سفیان، ہشیم، یزید بن زریع، ابن علیہ اور عیسیٰ بن یونس نے روایت کی۔',[3,4]))
part('اہل علم کی رائے',
 P('امام احمد، دارقطنی، ابن سعد اور (عباس کی نقل کے مطابق) ابن معین نے انہیں ثقہ کہا۔ معاویہ بن صالح نے ابن معین سے ضعیف ہونا نقل کیا۔ ابو حاتم نے کہا: شیخ ہیں، ان کی حدیث لکھی جاتی ہے۔ ابن سعد نے کہا: ان کی چند احادیث ہیں، وہ صاحب رائے اور فقیہ تھے۔',[5,6,7,8]))
out=[{'replace':435,'ur':'عثمان بتی رحمہ اللہ','ar':'عثمان البتي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/148–149)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/385_uthman_batti.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
