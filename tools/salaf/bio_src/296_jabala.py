#!/usr/bin/env python3
"""Writes tools/salaf/bio/296_jabala.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1037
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
 P('جبلہ بن سحیم تیمی رحمہ اللہ کے نام کے ساتھ صحاح ستہ کی «ع» کی علامت ہے؛ کہا گیا کہ وہ شیبانی تھے۔ امام ذہبی نے انہیں کوفہ کے ثقہ تابعین میں شمار کیا۔',[0,1]),
 PS('ابن سعد نے انہیں «جبلہ بن سحیم شیبانی» لکھا ہے۔',8,429)),
part('اساتذہ اور شاگرد',
 P('انہوں نے معاویہ، ابن عمر، عبد اللہ بن زبیر، حنظلہ (ایک صحابی) اور کئی دوسروں سے روایت کی۔',[2]),
 P('ان سے ابو اسحاق شیبانی، حجاج بن ارطاۃ، شعبہ، ثوری، قیس بن ربیع اور دوسروں نے روایت کی۔',[3])),
part('ائمہ کے اقوال',
 P('یحییٰ قطان اور ابن معین نے انہیں ثقہ کہا۔ شعبہ اور سفیان ان کی توثیق کرتے تھے۔ ان کی تقریباً بیس احادیث ہیں، اور ایسا ہی ان کے ہم مرتبہ آدم بن علی کا حال ہے۔',[4,6,7,8])),
part('وفات',
 P('خلیفہ بن خیاط نے کہا: ان کی وفات 125 ہجری میں ہوئی۔',[5]),
 PS('ابن سعد نے لکھا: ان کی وفات ولید بن یزید کے فتنے میں ہوئی۔ ہم ان دونوں اقوال میں سے کسی ایک پر ترجیح کا حکم نہیں لکھتے۔',8,429))

out=[{'replace':346,'ur':'جبلہ بن سحیم تیمی رحمہ اللہ','ar':'جبلة بن سحيم التيمي رحمه الله (ت ١٢٥هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/315)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/296_jabala.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
