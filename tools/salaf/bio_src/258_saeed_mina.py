#!/usr/bin/env python3
"""Writes tools/salaf/bio/258_saeed_mina.json (Siyar row 993)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=993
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
 P('سعید بن مینا، کنیت ابو الولید، حجازی، امام ذہبی کے مطابق امام اور ثقہ تھے، اور ان کی احادیث صحاح میں ہیں۔',[0,1])),
part('اساتذہ اور شاگرد',
 P('وہ ابو ہریرہ، عبداللہ بن عمرو، جابر بن عبداللہ، ابن زبیر رضی اللہ عنہم اور ایک جماعت سے روایت کرتے تھے۔',[2]),
 P('ان سے ایوب سختیانی، زید بن ابی انیسہ، محمد بن اسحاق، سلیم بن حیان، حنظلہ بن ابی سفیان اور دوسرے حضرات نے روایت کی۔',[3])),
part('علماء کی رائے',
 P('امام احمد بن حنبل نے کہا: ثقہ ہیں۔ سیر میں ان کی وفات کا سال مذکور نہیں، اس لیے ہم کوئی سال نہیں لکھتے۔',[4]))

out=[{'replace':308,'ur':'سعید بن مینا حجازی رحمہ اللہ','ar':'سعيد بن مينا الحجازي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/245)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/258_saeed_mina.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
