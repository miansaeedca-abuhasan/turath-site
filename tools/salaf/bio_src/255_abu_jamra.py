#!/usr/bin/env python3
"""Writes tools/salaf/bio/255_abu_jamra.json (Siyar row 990)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=990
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
 P('ابو جمرہ نصر بن عمران ضبعی، بصری، امام ذہبی کے مطابق ائمہ ثقات میں سے ایک تھے۔',[0])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عباس، ابن عمر رضی اللہ عنہم، زہدم جرمی، عائذ بن عمرو مزنی اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے ایوب سختیانی، معمر، شعبہ، دونوں حماد، ابراہیم بن طہمان، عباد بن عباد مہلبی اور دوسرے حضرات نے روایت کی۔',[2]),
 P('امیر یزید بن مہلب انہیں اپنے ساتھ خراسان لے گئے، وہ وہاں کچھ مدت رہے، پھر بصرہ لوٹ آئے۔ مخلد بن یزید کہتے ہیں: میں نے ابو جمرہ کو دیکھا کہ ان کے دانت سونے سے بندھے ہوئے تھے۔',[3,4])),
part('ابن عباس رضی اللہ عنہما کی مجلس',
 P('ابو جمرہ کہتے ہیں: میں ابن عباس رضی اللہ عنہما کے ساتھ بیٹھا کرتا تھا اور وہ مجھے اپنے ساتھ اپنی چارپائی پر بٹھاتے تھے، ایک بار مجھ سے کہا: میرے پاس ٹھہر جاؤ، یہاں تک کہ میں تمہارے لیے اپنے مال میں سے ایک حصہ مقرر کر دوں۔ تو میں دو مہینے ان کے ساتھ رہا۔ '+N,[7,8]),
 P('یحییٰ بن معین نے کہا: ابو جمرہ اور ابو حمزہ دونوں نے ابن عباس رضی اللہ عنہما سے روایت کی ہے۔ ابو جمرہ ضبعی نصر بن عمران ہیں، اور ابو حمزہ عمران بن ابی عطاء واسطی ہیں، ثقہ۔',[5,6])),
part('علماء کی رائے اور وفات',
 P('ابن سعد نے کہا: ابو جمرہ ثقہ ہیں۔',[9]),
 P('ان کی وفات یوسف بن عمر کی عراق پر ولایت کے دوران ہوئی۔ دوسروں نے کہا: وہ 127 ہجری کے آخر میں سرخس میں فوت ہوئے، اور ایک قول 128 ہجری کا ہے۔',[10,11,12]))

out=[{'replace':305,'ur':'ابو جمرہ ضبعی رحمہ اللہ','ar':'أبو جمرة الضبعي رحمه الله (ت ١٢٧هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/243–244)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/255_abu_jamra.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
