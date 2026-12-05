#!/usr/bin/env python3
"""Writes tools/salaf/bio/465_imran_hudayr.json (Siyar row 1256)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1256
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
 P('عمران بن حدیر، ابو عبیدہ سدوسی بصری رحمہ اللہ۔ امام ذہبی نے انہیں امام اور حجت لکھا ہے۔',[0]),
 P('انہوں نے ابو عثمان نہدی، عبداللہ بن شقیق، ابو قلابہ اور عکرمہ سے حدیث بیان کی، اور انہوں نے انس بن مالک رضی اللہ عنہ کے پیچھے نماز پڑھی۔ ان سے شعبہ، حماد بن زید، وکیع، عثمان بن عمر اور عثمان بن ہیثم مؤذن نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال',
 P('یزید بن ہارون نے کہا: وہ لوگوں میں سب سے زیادہ ثقہ لوگوں میں سے تھے۔',[3]),
 P('علی بن مدینی نے کہا: وہ بصرہ کے سب سے زیادہ ثقہ شیخوں میں سے ہیں۔',[4]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 149 ہجری میں ہوئی، رحمہ اللہ۔',[5]))
out=[{'replace':515,'ur':'عمران بن حدیر سدوسی رحمہ اللہ','ar':'عمران بن حدير السدوسي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/363–364)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/465_imran_hudayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
