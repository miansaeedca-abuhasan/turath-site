#!/usr/bin/env python3
"""Writes tools/salaf/bio/313_sayyar.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1064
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
 P('سیار بن وردان ابو الحکم واسطی عنزی رحمہ اللہ، ان کے نام کے ساتھ ستہ کی علامت ہے۔ امام ذہبی نے انہیں امام، حجت، قدوہ اور ربانی لکھا ہے۔ صاحب حلیہ نے انہیں «عبادت گزار، صبر کرنے والے» کہا ہے۔',[0,5])),
part('اساتذہ اور شاگرد',
 P('انہوں نے طارق بن شہاب، ابو وائل شقیق، ابو حازم اشجعی اور عامر شعبی سے روایت کی، اور شعبی سے بہت روایت کی۔',[1]),
 P('ان سے شعبہ، مسعر، سفیان ثوری، خلف بن خلیفہ، ہشیم بن بشیر اور دوسروں نے روایت کی۔',[2])),
part('ائمہ کے اقوال اور ان کے واقعات',
 P('امام احمد بن حنبل نے کہا: وہ ثقہ اور ثبت ہیں۔',[3]),
 P('ہشیم نے کہا: ہم ان کے پاس گئے تو وہ رو رہے تھے؛ ہم نے کہا: آپ کو کس بات نے رلایا؟ انہوں نے کہا: مجھ سے پہلے عبادت گزاروں کو جس بات نے رلایا۔',[6]),
 P('فضیل بن عیاض نے کہا: سیار ابو الحکم عمدہ کپڑوں میں مالک بن دینار کے پاس آئے تو مالک نے کہا: آپ جیسا شخص یہ لباس پہنتا ہے؟ انہوں نے کہا: میرے کپڑے آپ کے نزدیک مجھے گراتے ہیں یا بلند کرتے ہیں؟ مالک نے کہا: گراتے ہیں۔ انہوں نے کہا: یہی تو تواضع ہے۔ پھر کہا: اے مالک! مجھے ڈر ہے کہ آپ کے دونوں کپڑوں نے آپ کو لوگوں کی نظر میں وہ مقام دے دیا ہو جو اللہ کی نظر میں نہیں دیا۔ ہم اس سند پر حکم نہیں لکھتے۔',[7,8,9])),
part('وفات',
 P('ان کی وفات 122 ہجری میں ہوئی۔',[4]))
out=[{'replace':363,'ur':'سیار بن وردان ابو الحکم رحمہ اللہ','ar':'سيار بن وردان أبو الحكم رحمه الله (ت ١٢٢هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/391–392)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/313_sayyar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
