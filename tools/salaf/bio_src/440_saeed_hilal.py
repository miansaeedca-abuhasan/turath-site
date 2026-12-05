#!/usr/bin/env python3
"""Writes tools/salaf/bio/440_saeed_hilal.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1229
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
 P('سعید بن ابی ہلال لیثی (ان کے آزاد کردہ)، ابو العلاء مصری رحمہ اللہ، امام، حافظ، فقیہ، ثقہ لوگوں میں سے ایک۔ انہوں نے نعیم مجمر، عون بن عبداللہ بن عتبہ، قاسم بن ابی بزہ، قتادہ، زید بن اسلم، عمارہ بن غزیہ، ابو بکر بن حزم، نافع اور ابن شہاب سے روایت کی، اور جابر رضی اللہ عنہ وغیرہ سے مرسل روایت کی۔ ان سے خالد بن یزید، عمرو بن حارث، ہشام بن سعد اور لیث بن سعد نے روایت کی۔ کہا گیا کہ وہ مدینہ میں پلے بڑھے، اور ان سے سعید مقبری نے بھی روایت کی جو ان کے شیوخ میں سے ہیں۔',[0,1,2,3,9]))
part('ائمہ کے اقوال',
 P('ابو حاتم نے کہا: ان میں کوئی حرج نہیں۔',[4]))
part('ولادت اور وفات',
 P('ان کی ولادت 70 ہجری میں ہوئی۔ ابن یونس نے کہا: ان کی وفات 135 ہجری میں ہوئی۔ ابن حبان نے کہا: 149 ہجری میں۔ ہم ان میں سے کسی ایک قول کو ترجیح نہیں دیتے۔',[5,6,7,8]))
out=[{'replace':490,'ur':'سعید بن ابی ہلال لیثی رحمہ اللہ','ar':'سعيد بن أبي هلال الليثي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/303–304)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/440_saeed_hilal.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
