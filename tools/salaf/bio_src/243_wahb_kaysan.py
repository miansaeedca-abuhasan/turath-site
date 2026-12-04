#!/usr/bin/env python3
"""Writes tools/salaf/bio/243_wahb_kaysan.json (Siyar row 978)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=978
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
 P('وہب بن کیسان، کنیت ابو نعیم، اسدی، مدنی، معلم (مؤدب) اور فقیہ تھے، آل زبیر بن عوام کے موالی میں سے تھے۔',[0]),
 P('انہوں نے ابو ہریرہ رضی اللہ عنہ کو دیکھا۔',[1])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عباس، ابو سعید خدری، جابر، ابن زبیر اور عمر بن ابی سلمہ رضی اللہ عنہم سے روایت کی۔',[2]),
 P('ان سے عبیداللہ بن عمر، ہشام بن عروہ، ابن اسحاق، مالک اور دوسرے حضرات نے روایت کی، اور ان سب نے انہیں ثقہ قرار دیا۔',[3])),
part('وفات',
 P('ان کی وفات 127 ہجری میں ہوئی۔ یہ تعارف سیر اعلام النبلاء کے مختصر اندراج پر مبنی ہے۔',[4]))

out=[{'replace':293,'ur':'وہب بن کیسان ابو نعیم رحمہ اللہ','ar':'وهب بن كيسان أبو نعيم رحمه الله (ت ١٢٧هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/226)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/243_wahb_kaysan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
