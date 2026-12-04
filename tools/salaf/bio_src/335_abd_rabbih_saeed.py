#!/usr/bin/env python3
"""Writes tools/salaf/bio/335_abd_rabbih_saeed.json (Siyar row 1097)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1099
S=segs(row(R));PG=locate(S,40)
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
 P('عبد ربہ بن سعید انصاری رحمہ اللہ، امام یحییٰ بن سعید انصاری کے بھائی۔ ان کے نام کے ساتھ ’’ع‘‘ کی علامت ہے، یعنی چھے کتب کے مؤلفین نے ان سے روایت لی۔',[0]),
 PS('ابن سعد نے ان کا پورا نسب عبد ربہ بن سعید بن قیس بن عمرو بن سہل لکھا ہے اور یہ کہ ان کی والدہ ام ولد تھیں، یہی یحییٰ بن سعید کی بھی والدہ ہیں۔ ان کی اولاد میں سعیدہ (جن کا نکاح محمد بن اسعد سے ہوا) اور فاطمہ (جن کا نکاح عبدالحمید بن یحییٰ بن سعید سے ہوا) کا ذکر ہے۔',7,'518'))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو امامہ بن سہل، ابو سلمہ بن عبدالرحمن، عمرہ اور ایک جماعت سے روایت کی۔',[0]),
 P('ان سے عطاء بن ابی رباح (جو ان کے اساتذہ میں سے تھے)، شعبہ، عمرو بن حارث، لیث بن سعد اور ابن عیینہ نے روایت کی۔',[1]))
part('علماء کے اقوال',
 P('امام احمد بن حنبل نے انہیں ثقہ کہا۔',[2]),
 P('یحییٰ قطان نے کہا: وہ زندہ دل اور تیز ذہن (حیّ الفؤاد، وقّاد) تھے۔',[3]),
 PS('ابن سعد نے کہا: وہ ثقہ اور کثیر الحدیث تھے، مگر اپنے بھائی یحییٰ بن سعید سے کم درجے کے۔',7,'518'))
part('وفات',
 P('امام ذہبی نے ان کی وفات 139 ہجری میں لکھی ہے۔',[4]),
 PS('ابن سعد نے بھی ان کی وفات سن 139 ہجری میں لکھی ہے۔',7,'518'))
out=[{'replace':385,'ur':'عبد ربہ بن سعید انصاری رحمہ اللہ','ar':'عبد ربه بن سعيد الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/482)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/335_abd_rabbih_saeed.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
