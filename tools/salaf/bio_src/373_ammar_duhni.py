#!/usr/bin/env python3
"""Writes tools/salaf/bio/373_ammar_duhni.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1149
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
 P('عمار دہنی، ابو معاویہ عمار بن معاویہ بن اسلم بجلی کوفی رحمہ اللہ۔ امام ذہبی نے انہیں امام اور محدث لکھا ہے۔ «دہنی» کی نسبت کے بارے میں مذکور ہے کہ بنو عبدالقیس میں بھی دہن بن عذرہ ہے۔',[0,1]),
 P('انہوں نے سعید بن جبیر، ابراہیم نخعی، ابراہیم تیمی، ابو سلمہ بن عبدالرحمن، سالم بن ابی جعد اور ابو الطفیل (جنہوں نے نبی صلی اللہ علیہ وسلم کو دیکھا) سے روایت کی۔ ان سے شعبہ، سفیان، اسرائیل، شریک، ابن عیینہ، عبیدہ بن حمید اور ان کے بیٹے معاویہ بن عمار نے روایت کی۔',[2,3]))
part('اہل علم کی رائے',
 P('احمد بن حنبل اور ایک جماعت نے انہیں ثقہ کہا۔',[4]))
part('وفات',
 P('مطین نے کہا: ان کی وفات 133 ہجری میں ہوئی۔',[5,6]))
out=[{'replace':423,'ur':'عمار دہنی رحمہ اللہ','ar':'عمار الدهني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/138)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/373_ammar_duhni.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
