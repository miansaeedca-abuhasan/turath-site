#!/usr/bin/env python3
"""Writes tools/salaf/bio/310_muhammad_ansari.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1060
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
 P('محمد بن عبد الرحمٰن بن عبد اللہ انصاری نجاری مدنی رحمہ اللہ، ابو عبد اللہ کنیت، مدینہ کے امیر تھے۔ ان کے نام کے ساتھ ستہ کی علامت ہے۔ ان کے دادا کے دادا سیدنا سعد بن زرارہ رضی اللہ عنہ کو صحبت حاصل تھی؛ اور یہ بھی کہا گیا کہ عبد الرحمٰن بن سعد کو بھی صحبت حاصل تھی۔',[0,2,3]),
 P('کبھی نسب میں «سعد» کی جگہ «اسعد» آیا ہے؛ امام ذہبی کے مطابق اسعد ان کے نانا تھے۔',[1])),
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنی پھوپھی عمرہ فقیہہ، اپنے ماموں یحییٰ بن اسعد (جن کے بارے میں کہا گیا کہ وہ صحابی ہیں)، اعرج، ابن کعب بن مالک، محمد بن عمرو بن حسن اور ایک جماعت سے روایت کی۔',[4,5]),
 P('ان سے یحییٰ بن ابی کثیر اور یحییٰ بن سعید انصاری (جو ان کے ہم عمر تھے)، شعبہ بن حجاج، سفیان بن عیینہ اور دوسروں نے روایت کی۔',[6])),
part('توثیق، امارت اور وفات',
 P('ابن سعد اور دوسروں نے انہیں ثقہ قرار دیا۔',[7]),
 P('وہ عمر بن عبد العزیز کی طرف سے مدینہ کے امیر بنائے گئے۔',[8]),
 P('ان کی وفات 124 ہجری میں ہوئی۔',[9]))
out=[{'replace':360,'ur':'محمد بن عبدالرحمٰن انصاری رحمہ اللہ','ar':'محمد بن عبد الرحمن الأنصاري رحمه الله (ت ١٢٤هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/386–387)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/310_muhammad_ansari.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
