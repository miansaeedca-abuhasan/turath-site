#!/usr/bin/env python3
"""Writes tools/salaf/bio/293_ali_aqmar.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1034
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
 P('علی بن اقمر بن عمرو بن حارث ہمدانی وادعی کوفی رحمہ اللہ کو امام ذہبی نے امام لکھا ہے؛ ان کی کنیت ابو وازع ہے اور ان کے نام کے ساتھ صحاح ستہ کی «ع» کی علامت ہے۔',[0]),
 PS('ابن سعد نے ان کا نسب یوں لکھا: علی بن اقمر بن عمرو بن حارث بن معاویہ بن عمرو بن حارث بن ربیعہ بن عبد اللہ بن وادعہ، ہمدان سے۔',8,428)),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو جحیفہ سوائی اور اسامہ بن شریک رضی اللہ عنہما سے حدیث بیان کی، اور اغر ابو مسلم، ابو حذیفہ سلمہ بن صہیبہ، ابو الاحوص عوف جشمی اور ایک جماعت سے بھی۔',[1,2]),
 P('ان سے اعمش، شعبہ، سفیان ثوری، حسن بن صالح، شریک قاضی اور دوسروں نے روایت کی۔',[3])),
part('جرح و تعدیل',
 P('امام ذہبی نے لکھا کہ ایک جماعت نے انہیں ثقہ کہا ہے۔ ان کی وفات کا سال اس مقام (سیر کے اندراج) میں مذکور نہیں۔',[4]))

out=[{'replace':343,'ur':'علی بن اقمر ہمدانی رحمہ اللہ','ar':'علي بن الأقمر الهمداني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/313)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/293_ali_aqmar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
