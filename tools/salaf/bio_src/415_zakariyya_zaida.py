#!/usr/bin/env python3
"""Writes tools/salaf/bio/415_zakariyya_zaida.json (Siyar row 1194)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1194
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
 P('زکریا بن ابی زائدہ، ابو یحییٰ ہمدانی کوفی رحمہ اللہ، کوفہ کے قاضی۔ انہوں نے شعبی، مصعب بن شیبہ، خالد بن سلمہ، سعید بن ابی بردہ اور دیگر سے روایت کی۔ امام ذہبی نے لکھا: وہ ادراک کے لحاظ سے چھوٹے تابعین میں شمار ہوتے ہیں، ورنہ مجھے صحابہ سے ان کی کوئی روایت معلوم نہیں۔',[0,1,2]),
 P('ان سے ان کے بیٹے حافظ یحییٰ، شعبہ، ثوری، ابن مبارک، قطان، وکیع، ابو نعیم اور عبیداللہ نے روایت کی۔',[3]))
part('ائمہ کے اقوال',
 P('احمد نے کہا: ثقہ ہیں، حدیث میں شیریں ہیں۔ ابو زرعہ نے کہا: «صویلح» ہیں۔ ابو حاتم نے کہا: حدیث میں نرم (لین) ہیں اور تدلیس کرتے ہیں۔ امام ذہبی نے کہا: ان کی حدیث قوی ہے۔',[4,5,6,7]))
part('وفات',
 P('امام ذہبی نے کہا: ان کی وفات 149 ہجری میں ہوئی۔',[7]))
out=[{'replace':465,'ur':'زکریا بن ابی زائدہ رحمہ اللہ','ar':'زكريا بن أبي زائدة رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/202–203)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/415_zakariyya_zaida.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
