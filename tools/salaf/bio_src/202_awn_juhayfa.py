#!/usr/bin/env python3
"""Writes tools/salaf/bio/202_awn_juhayfa.json (Siyar row 923)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=923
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
 P('شہرت: عون بن ابی جحیفہ وہب سوائی رحمہ اللہ، ابن عبد اللہ سوائی، کوفی۔',[0]),
 P('ان کے والد سیدنا ابو جحیفہ وہب بن عبد اللہ سوائی رضی اللہ عنہ صحابی ہیں۔',[1]),
 P('امام یحییٰ بن معین نے ان کی توثیق کی۔',[3]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے والد، منذر بن جریر بن عبد اللہ اور عبد الرحمن بن سمیر سے روایت کی۔',[1]),
 P('ان سے مالک بن مغول، حجاج بن ارطاۃ، عمر بن ابی زائدہ، شعبہ، سفیان ثوری اور قیس بن ربیع نے روایت کی۔',[2]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ 120 ہجری سے پہلے فوت ہوئے۔',[4]),
 PT('تاریخ الاسلام میں 116 ہجری کی وفات پانے والوں میں ان کا نام بھی لکھا ہے۔ ہم کسی ایک سال کو سیر کے اس بیان کے ساتھ معین نہیں کرتے۔',7,'312–313'))
out=[{'replace':252,'ur':'عون بن ابی جحیفہ سُوائی رحمہ اللہ','ar':'عون بن أبي جحيفة السوائي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/105)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/202_awn_juhayfa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
