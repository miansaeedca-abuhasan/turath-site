#!/usr/bin/env python3
"""Writes tools/salaf/bio/263_bakr_sawada.json (Siyar row 998)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=998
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
 P('بکر بن سوادہ، کنیت ابو ثمامہ، جذامی، مصری فقیہ تھے۔ ان کی روایات مسلم اور سنن اربعہ میں ہیں۔',[0])),
part('اساتذہ اور شاگرد',
 P('انہوں نے عبداللہ بن عمرو بن عاص، سہل بن سعد رضی اللہ عنہم، سعید بن مسیب، ابو سالم جیشانی، عطاء بن یسار اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے عمرو بن حارث، لیث، ابن لہیعہ اور دوسرے حضرات نے روایت کی۔',[2])),
part('علماء کی رائے اور وفات',
 P('نسائی نے انہیں ثقہ قرار دیا، مسلم نے ان سے احتجاج کیا اور بخاری نے استشہاد کیا۔',[3]),
 P('وہ 128 ہجری میں مصر میں فوت ہوئے۔',[4]))

out=[{'replace':313,'ur':'بکر بن سوادہ جذامی رحمہ اللہ','ar':'بكر بن سوادة الجذامي رحمه الله (ت ١٢٨هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/250)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/263_bakr_sawada.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
