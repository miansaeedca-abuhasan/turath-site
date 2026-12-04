#!/usr/bin/env python3
"""Writes tools/salaf/bio/211_iyas.json (Siyar row 941)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=941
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
 P('شہرت: ایاس بن معاویہ بن قرہ مزنی، بصری؛ کنیت ابو واثلہ؛ بصرہ کے قاضی۔ امام ذہبی نے انہیں یوں بیان کیا: علامہ، قاضی بصرہ۔',[0]),
 P('ان کے بارے میں ضرب المثل تھی کہ ذہانت، فراست، سرداری اور عقل میں ان کی مثال دی جاتی ہے۔ ان سے بہت کم روایت منقول ہے۔',[3,4]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے والد، سیدنا انس رضی اللہ عنہ، سعید بن مسیب اور سعید بن جبیر سے روایت کی۔',[1]),
 P('ان سے خالد حذاء، شعبہ، حماد بن سلمہ، معاویہ بن عبد الکریم «الضائع» اور دوسروں نے روایت کی۔',[2]))
part('علماء کے اقوال اور حالات',
 P('ابن معین نے انہیں ثقہ قرار دیا۔ صحیح مسلم کے مقدمہ میں ان کا ایک ذکر آیا ہے۔',[5,6]),
 P('امام ذہبی نے لکھا: ہمارے شیخ مزی نے اپنی «تہذیب الکمال» میں اور ان سے پہلے ابن عساکر نے ان کے تمام حالات جمع کر دیے ہیں۔',[7]),
 P('امام ذہبی نے لکھا: ان کی وفات 121 ہجری میں ہوئی، جب وہ ادھیڑ عمر (کہل) تھے۔',[8]))
out=[{'replace':261,'ur':'ایاس بن معاویہ مزنی رحمہ اللہ','ar':'إياس بن معاوية المزني رحمه الله (ت ١٢١هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/155)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/211_iyas.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
