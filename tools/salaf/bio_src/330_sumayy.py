#!/usr/bin/env python3
"""Writes tools/salaf/bio/330_sumayy.json (Siyar row 1091)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1091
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
 P('سُمَیّ مدنی رحمہ اللہ؛ ان کے نام کے ساتھ ’’ع‘‘ کی علامت ہے، یعنی چھے کتب کے مؤلفین نے ان سے روایت لی۔ امام ذہبی نے انہیں حافظ اور حجت لکھا ہے۔ وہ ابو بکر بن عبدالرحمن بن حارث بن ہشام فقیہ کے آزاد کردہ غلام تھے۔ امام احمد بن حنبل اور دوسروں نے انہیں ثقہ کہا۔ وہ مدینہ کے علمائے حدیث میں سے تھے۔',[0,1,3,5]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے آقا ابو بکر بن عبدالرحمن، سعید بن مسیب، ابو صالح سمان اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے ابن عجلان، مالک، سفیان ثوری، ورقاء بن عمر، سفیان بن عیینہ اور دوسروں نے روایت کی۔',[2]))
part('وفات',
 P('وہ 131 ہجری میں قدید کے واقعے کے دن قتل ہوئے۔',[4]))
out=[{'replace':380,'ur':'سُمَیّ مدنی رحمہ اللہ','ar':'سمي المدني رحمه الله (ت ١٣١هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/462)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/330_sumayy.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
