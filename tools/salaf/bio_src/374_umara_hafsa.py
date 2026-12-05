#!/usr/bin/env python3
"""Writes tools/salaf/bio/374_umara_hafsa.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1150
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
 P('عمارہ بن ابی حفصہ بصری رحمہ اللہ، عتکی (بنو عتیک کے آزاد کردہ)، عبدالعزیز بن ابی رواد کے چچا زاد۔ ان کی روایت بخاری اور سنن اربعہ میں ہے۔',[0]),
 P('انہوں نے ابو عثمان نہدی، ابو مجلز لاحق، عکرمہ، حسن اور ایک جماعت سے روایت کی۔ ان سے شعبہ، یزید بن زریع، عبدالوارث، یزید بن ہارون، علی بن عاصم اور دیگر نے روایت کی۔',[1,2]))
part('اہل علم کی رائے',
 P('یحییٰ بن معین اور دیگر نے انہیں ثقہ کہا۔',[3]),
 P('ان کے بیٹے حرمی بن عمارہ ان سے سماع نہ پا سکے۔',[4]))
part('وفات',
 P('خلیفہ بن خیاط نے کہا: ان کی وفات 132 ہجری میں ہوئی۔',[5]))
out=[{'replace':424,'ur':'عمارہ بن ابی حفصہ بصری رحمہ اللہ','ar':'عمارة بن أبي حفصة البصري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/138)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/374_umara_hafsa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
