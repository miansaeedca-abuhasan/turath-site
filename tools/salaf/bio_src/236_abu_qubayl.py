#!/usr/bin/env python3
"""Writes tools/salaf/bio/236_abu_qubayl.json (Siyar row 971)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=971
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
 P('شہرت: ابو قبیل معافری، حیی بن ہانی بن ناضر (نام کا حرف «ض» نقطے والا ہے)، یمنی؛ وہ مصر آ کر وہیں رہائش پذیر ہوئے۔ امام ذہبی نے انہیں محدث لکھا، اور کہا گیا: ان کا نام حُیَیّ ہے۔ سیر کے متن میں ان کے نام کے ساتھ «ت، س» کی علامت ہے، یعنی ترمذی اور نسائی میں ان کی روایات ہیں۔',[0,5]))
part('اساتذہ اور شاگرد',
 P('انہوں نے عقبہ بن عامر، عبد اللہ بن عمرو رضی اللہ عنہم اور شفی بن ماتع سے روایت کی۔',[1]),
 P('ان سے یحییٰ بن ایوب، لیث بن سعد، ضمام بن اسماعیل، بکر بن مضر اور ایک جماعت نے روایت کی۔ احمد بن حنبل نے انہیں ثقہ کہا۔',[2,3]))
part('ان کا بیان اور وفات',
 P('ضمام نے ان سے روایت کیا: ہمارے پاس یمن میں عثمان رضی اللہ عنہ کی شہادت کی خبر آئی تو ہم گھبرا گئے۔ '+N,[4]),
 P('ابن یونس نے کہا: وہ 128 ہجری میں فوت ہوئے۔ امام ذہبی نے کہا: شاید وہ سو سال سے تجاوز کر گئے ہوں۔',[6,7]),
 PS('ابن سعد نے لکھا: ابو قبیل معافری کا نام حیی بن ہانی ہے؛ وہ عثمان بن عفان رضی اللہ عنہ کی شہادت کو یاد رکھتے تھے، ان کی احادیث ہیں، اور وہ مروان بن محمد کی خلافت میں 127 ہجری میں فوت ہوئے۔ ہم ان دونوں اقوال میں کسی کو ترجیح نہیں دیتے۔',9,518))
out=[{'replace':286,'ur':'ابو قبیل معافری حیی بن ہانی رحمہ اللہ','ar':'أبو قبيل المعافري حيي بن هانئ رحمه الله (ت ١٢٨هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/214–215)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/236_abu_qubayl.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
