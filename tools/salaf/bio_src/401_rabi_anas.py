#!/usr/bin/env python3
"""Writes tools/salaf/bio/401_rabi_anas.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1180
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
 P('ربیع بن انس بن زیاد بکری خراسانی، مروزی، بصری رحمہ اللہ۔ ان کی حدیث سنن اربعہ میں ہے۔ امام ذہبی نے انہیں اپنے زمانے میں مرو کا عالم لکھا ہے۔',[0,3,9]),
 P('انہوں نے سیدنا انس بن مالک رضی اللہ عنہ، ابو العالیہ ریاحی (جن سے بہت روایت کی) اور حسن بصری سے سنا۔ ان سے سلیمان تیمی، اعمش، حسین بن واقد، ابو جعفر رازی، عبدالعزیز بن مسلم، ابن مبارک اور دیگر نے روایت کی؛ لیث نے عبید اللہ بن زحر کے واسطے سے ان سے روایت کی اور سفیان ثوری نے ان سے ملاقات کی۔',[1,2,4]))
part('اہل علم کی رائے',
 P('ابو حاتم نے کہا: صدوق ہیں۔',[5]))
part('قید اور وفات',
 P('ابن ابی داؤد نے کہا: انہیں مرو میں تیس سال قید رکھا گیا۔ امام ذہبی نے لکھا: ابو مسلم نے انہیں نو سال قید رکھا، اور ابن مبارک نے حیلہ کر کے ان کے پاس پہنچ کر ان سے سنا۔ ہم ان میں سے کسی ایک قول کو ترجیح نہیں دیتے۔ کہا گیا ہے کہ ان کی وفات 139 ہجری میں ہوئی۔',[6,7,8]))
out=[{'replace':451,'ur':'ربیع بن انس بکری رحمہ اللہ','ar':'الربيع بن أنس البكري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/169–170)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/401_rabi_anas.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
