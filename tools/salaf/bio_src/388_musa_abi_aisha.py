#!/usr/bin/env python3
"""Writes tools/salaf/bio/388_musa_abi_aisha.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1164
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
 P('موسیٰ بن ابی عائشہ ہمدانی کوفی رحمہ اللہ، عبادت گزار اور عبادت گزار علماء میں سے ایک۔ ان کی روایت صحاح ستہ میں ہے۔',[0]),
 P('انہوں نے سعید بن جبیر، عبداللہ بن شداد، عبید اللہ بن عبداللہ بن عتبہ اور دیگر سے روایت کی۔ ان سے شعبہ، سفیان، زائدہ، ابو اسحاق فزاری، ابن عیینہ، عبیدہ بن حمید اور دیگر نے روایت کی۔',[1,2]))
part('اہل علم کی رائے',
 P('ابن عیینہ نے انہیں ثقہ کہا۔ جریر بن عبدالحمید نے کہا: میں جب انہیں دیکھتا تو اللہ یاد آ جاتا۔ قطان نے کہا: سفیان ان کی اچھی تعریف کرتے تھے۔',[3,4,5]))
part('عبادت',
 P('ابن عیینہ نے روایت کیا کہ موسیٰ بن ابی عائشہ کے ایک پڑوسی نے کہا: میں نے جب بھی سر اٹھایا انہیں نماز پڑھتے ہی دیکھا۔ ہم اس سند پر حکم نہیں لکھتے۔',[6]))
out=[{'replace':438,'ur':'موسیٰ بن ابی عائشہ ہمدانی رحمہ اللہ','ar':'موسى بن أبي عائشة الهمداني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/150–151)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/388_musa_abi_aisha.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
