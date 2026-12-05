#!/usr/bin/env python3
"""Writes tools/salaf/bio/382_wahib_maafiri.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1158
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
 P('واہب بن عبداللہ، ابو عبداللہ کعبی معافری مصری رحمہ اللہ، شیخ۔ امام بخاری نے ان کی روایت «الادب المفرد» میں لی ہے۔',[0,4]),
 P('انہوں نے سیدنا ابو ہریرہ، عقبہ بن عامر، ابن عمر، عبداللہ بن عمرو رضی اللہ عنہم اور حسان بن کریب وغیرہ سے روایت کی۔ ان سے عبدالرحمن بن شریح، لیث بن سعد، رجاء بن ابی عطاء، ضمام بن اسماعیل اور ابن لہیعہ نے روایت کی۔',[1,2]))
part('اہل علم کی رائے',
 P('ابن حبان نے انہیں ثقہ کہا۔ امام ذہبی نے لکھا کہ انہیں طویل عمر ملی۔',[3,5]))
part('وفات',
 P('ان کی وفات برقہ میں 137 ہجری میں ہوئی۔',[6]))
out=[{'replace':432,'ur':'واہب بن عبد اللہ معافری رحمہ اللہ','ar':'واهب بن عبد الله المعافري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/147)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/382_wahib_maafiri.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
