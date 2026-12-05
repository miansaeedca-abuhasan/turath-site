#!/usr/bin/env python3
"""Writes tools/salaf/bio/364_yaqub_utba.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1138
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
 P('یعقوب بن عتبہ بن مغیرہ بن اخنس ثقفی رحمہ اللہ۔ امام ذہبی نے انہیں سیرت کے علماء میں سے ایک لکھا ہے۔ انہوں نے عروہ، عکرمہ اور یزید بن ہرمز سے روایت کی، اور انہوں نے سائب بن یزید رضی اللہ عنہ کو دیکھا۔',[0,1,2]),
 P('ان سے ابن اسحاق، ابن ماجشون، ابراہیم بن سعد، ولید بن مسافر اور دوسروں نے روایت کی۔ وہ علم اور ورع والے تھے اور صدقات کے معاملات کی نگرانی کرتے تھے۔',[3,4]))
part('اہل علم کی رائے',
 P('ابن معین اور دوسروں نے انہیں ثقہ کہا۔',[5]))
part('وفات',
 P('ان کی وفات 128 ہجری میں ہوئی۔',[6]))
out=[{'replace':414,'ur':'یعقوب بن عتبہ ثقفی رحمہ اللہ','ar':'يعقوب بن عتبة الثقفي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/124)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/364_yaqub_utba.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
