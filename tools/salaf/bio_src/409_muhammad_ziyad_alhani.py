#!/usr/bin/env python3
"""Writes tools/salaf/bio/409_muhammad_ziyad_alhani.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1188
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
 P('محمد بن زیاد الہانی رحمہ اللہ، حمص کے محدث۔ ان کی روایت بخاری اور سنن اربعہ میں ہے۔ «الہان» ہمدان کا بھائی ہے؛ دونوں مالک بن زید بن اوسلہ قحطانی کے بیٹے ہیں۔',[0,1]),
 P('انہوں نے سیدنا ابو امامہ باہلی رضی اللہ عنہ، ابو عنبہ خولانی، عبداللہ بن بسر اور ابو راشد حبرانی سے روایت کی۔ ان سے اسماعیل بن عیاش، بقیہ، محمد بن حرب، عبداللہ بن سالم اور محمد بن حمیر نے روایت کی۔',[2,3]))
part('اہل علم کی رائے',
 P('امام احمد اور دیگر نے انہیں ثقہ کہا۔',[4]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات «چالیس کے لگ بھگ» میں ہوئی؛ سال متعین نہیں بتایا گیا۔',[5]))
out=[{'replace':459,'ur':'محمد بن زیاد الہانی رحمہ اللہ','ar':'محمد بن زياد الألهاني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/188)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/409_muhammad_ziyad_alhani.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
