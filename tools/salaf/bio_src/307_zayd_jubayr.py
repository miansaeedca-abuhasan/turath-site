#!/usr/bin/env python3
"""Writes tools/salaf/bio/307_zayd_jubayr.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1051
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
 P('زید بن جبیر طائی کوفی رحمہ اللہ کو امام ذہبی نے ثقہ تابعین میں شمار کیا ہے؛ ان کے نام کے ساتھ علامت (ع) ہے۔ ابن عمر رضی اللہ عنہما سے ان کی حدیث صحیح کتابوں میں ہے۔',[0,1]),
 P('انہوں نے خشف بن مالک اور ابو یزید ضبی سے روایت کی؛ اور ان سے حجاج بن ارطاۃ، شعبہ، ثوری، اسرائیل، زہیر، ابو عوانہ اور دوسروں نے روایت کی۔',[2,3])),
part('جرح و تعدیل',
 P('یحییٰ بن معین نے ان کو ثقہ کہا۔ احمد بن حنبل نے کہا: صالح الحدیث ہیں۔ نسائی وغیرہ نے کہا: ان میں کوئی حرج نہیں۔',[4,5,6]),
 P('امام ذہبی نے لکھا: ان کی مجموعی احادیث سات ہیں۔ اور انہوں نے لکھا کہ عجلی کو وہم ہوا جب انہوں نے کہا کہ وہ تابعی نہیں۔ ان کی وفات کا سال اس اندراج میں مذکور نہیں۔',[7,8]))

out=[{'replace':357,'ur':'زید بن جبیر طائی رحمہ اللہ','ar':'زيد بن جبير الطائي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/369–370)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/307_zayd_jubayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
