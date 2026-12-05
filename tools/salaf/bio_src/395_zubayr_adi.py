#!/usr/bin/env python3
"""Writes tools/salaf/bio/395_zubayr_adi.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1171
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
 P('زبیر بن عدی، ابو عدی ہمدانی یامی کوفی رحمہ اللہ، علامہ اور ثقہ، رے کے قاضی۔ ان کی روایت صحاح ستہ میں ہے۔',[0]),
 P('انہوں نے سیدنا انس بن مالک رضی اللہ عنہ، ابو وائل شقیق، حارث اعور، ابراہیم نخعی اور مصعب بن سعد سے روایت کی۔ ان سے مالک بن مغول، مسعر، سفیان ثوری، بشر بن حسین اور ایک جماعت نے روایت کی۔',[1,2]))
part('اہل علم کی رائے',
 P('امام احمد نے انہیں ثقہ کہا۔ امام ذہبی نے لکھا کہ وہ فاضل اور صاحب سنت تھے۔ عجلی نے کہا: ثقہ، ثبت اور ابراہیم نخعی کے اصحاب میں سے ہیں۔',[3,4,5]))
part('حالات',
 P('وہ قتیبہ باہلی کے ساتھ تھے تو ابراہیم نخعی نے ان سے کہا: اللہ سے ڈرو، قتیبہ کے ساتھ قتل نہ ہو جانا۔ ہم اس خبر کی سند پر حکم نہیں لکھتے۔',[6]))
part('وفات',
 P('کہا گیا ہے کہ ان کی وفات 131 ہجری میں ہوئی۔',[7]))
out=[{'replace':445,'ur':'زبیر بن عدی ہمدانی رحمہ اللہ','ar':'الزبير بن عدي الهمداني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/157)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/395_zubayr_adi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
