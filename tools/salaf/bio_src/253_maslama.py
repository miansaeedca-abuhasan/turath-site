#!/usr/bin/env python3
"""Writes tools/salaf/bio/253_maslama.json (Siyar row 988)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=988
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
 P('مسلمہ بن عبد الملک بن مروان بن حکم اموی، کنیت ابو سعید اور ابو اصبغ، دمشقی، امیر اور لشکروں کے قائد تھے۔ ان کا لقب "الجرادۃ الصفراء" (زرد ٹڈی) تھا۔ امام ذہبی نے لکھا ہے کہ وہ اپنے سب بھائیوں سے خلافت کے زیادہ حق دار تھے۔',[0,1,7])),
part('روایت',
 P('ان سے یحییٰ بن یحییٰ غسانی اور معاویہ بن صالح نے روایت نقل کی، اور ان کی ایک حدیث سنن ابی داؤد میں ہے۔',[2,3])),
part('جہاد اور ذمہ داریاں',
 P('رومیوں کے مقابلے میں ان کے مشہور معرکے ہیں، اور انہوں نے ہی قسطنطنیہ پر چڑھائی کی۔ وہ خوش بخت قائد تھے۔ اپنے بھائی یزید کی طرف سے عراق کے والی رہے، پھر ارمینیہ کے۔',[4]),
 P('لیث نے کہا: 109 ہجری میں مسلمہ نے ترکوں اور سندھ سے جنگ کی۔',[5])),
part('وفات',
 P('خلیفہ بن خیاط نے کہا: مسلمہ 120 ہجری میں فوت ہوئے۔',[6]),
 P('ابو نخیلہ نے ان کی مدح میں اشعار کہے تھے، جو سیر میں ناقص ہیں، اس لیے ہم نے انہیں نقل نہیں کیا۔',[8,9,10,11]))

out=[{'replace':303,'ur':'مسلمہ بن عبد الملک رحمہ اللہ','ar':'مسلمة بن عبد الملك رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/241–242)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/253_maslama.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
