#!/usr/bin/env python3
"""Writes tools/salaf/bio/462_harith_yaqub.json (Siyar row 1252)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1252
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
 P('حارث بن یعقوب بن عبداللہ انصاری رحمہ اللہ، امام ذہبی کے الفاظ میں فضلاء تابعین اور عبادت گزاروں میں سے تھے۔ یہ عمرو بن حارث کے والد ہیں۔',[0]),
 P('انہوں نے عبدالرحمن بن شماسہ اور ابو حباب سعید بن یسار سے حدیث بیان کی، اور کہا گیا کہ وہ صحابی سہل بن سعد سے بھی روایت کرتے ہیں۔',[1,2]),
 P('ان سے ان کے بیٹے، ان کے رفیق یزید بن ابی حبیب، لیث اور بکر بن مضر نے روایت کی۔',[3]))
part('عبادت',
 P('ان کے والد یعقوب بھی عبادت گزاروں میں سے تھے، اور حارث بسا اوقات پوری رات نماز میں گزارتے تھے، رحمہ اللہ۔',[4]))
part('وفات',
 P('ان کی وفات 130 ہجری میں ہوئی۔',[5]))
out=[{'replace':512,'ur':'حارث بن یعقوب انصاری رحمہ اللہ','ar':'الحارث بن يعقوب الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/354)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/462_harith_yaqub.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
