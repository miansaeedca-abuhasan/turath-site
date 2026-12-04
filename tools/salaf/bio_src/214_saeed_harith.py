#!/usr/bin/env python3
"""Writes tools/salaf/bio/214_saeed_harith.json (Siyar row 945)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=945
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
 P('شہرت: سعید بن حارث بن ابی سعید بن معلیٰ انصاری، مدنی۔ امام ذہبی نے انہیں یوں بیان کیا: فقیہ، مدینہ کے قاضی۔ سیر کے متن میں ان کے نام کے ساتھ «ع» کی علامت ہے، یعنی چھ کتابوں میں ان کی روایات ہیں۔',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو ہریرہ، ابن عمر، ابو سعید خدری، جابر بن عبد اللہ رضی اللہ عنہم اور دوسروں سے روایت کی۔',[1]),
 P('ان سے زید بن ابی انیسہ، عمارہ بن غزیہ، عمرو بن حارث، محمد بن عمرو بن علقمہ، فلیح بن سلیمان اور دوسروں نے روایت کی۔',[2]))
part('علماء کے اقوال اور وفات',
 P('امام ذہبی نے لکھا: ان کی روایت سے احتجاج پر اتفاق ہے (یعنی ان کی حدیث کو دلیل بنانے پر اہل علم متفق ہیں)۔',[3]),
 P('امام ذہبی نے لکھا: ان کی وفات تقریباً 120 ہجری میں ہوئی اور وہ بوڑھے ہو چکے تھے۔',[4]))
out=[{'replace':264,'ur':'سعید بن حارث انصاری رحمہ اللہ','ar':'سعيد بن الحارث الأنصاري رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/164–165)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/214_saeed_harith.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
