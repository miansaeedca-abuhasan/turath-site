#!/usr/bin/env python3
"""Writes tools/salaf/bio/463_awam_hawshab.json (Siyar row 1253)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1253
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
 P('عوام بن حوشب بن یزید ربعی واسطی، ابو عیسیٰ رحمہ اللہ۔ امام ذہبی نے انہیں امام اور محدث لکھا ہے۔ ان کے کئی بھائی تھے؛ ان کے دادا یزید امام علی رضی اللہ عنہ کے ہاتھ پر مسلمان ہوئے تو انہوں نے انہیں اپنی پولیس کا ذمہ دار بنایا۔',[0,1]),
 P('انہوں نے ابراہیم نخعی، مجاہد، عمرو بن مرہ، سلمہ بن کہیل اور ایک جماعت سے حدیث بیان کی۔ ان سے ان کے بیٹے سلمہ، بھتیجے شہاب بن خراش، شعبہ، ہشیم، یزید بن ہارون، محمد بن یزید اور دیگر نے روایت کی۔',[2,3]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل نے ان کا ذکر کیا تو کہا: ثقہ ثقہ۔',[4]),
 P('یزید بن ہارون نے کہا: وہ امر بالمعروف اور نہی عن المنکر کرنے والے تھے۔',[5]))
part('وفات',
 P('اسی عبارت کے تسلسل میں ان کی وفات 148 ہجری لکھی ہے۔',[6]))
out=[{'replace':513,'ur':'عوام بن حوشب واسطی رحمہ اللہ','ar':'العوام بن حوشب الواسطي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/354–355)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/463_awam_hawshab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
