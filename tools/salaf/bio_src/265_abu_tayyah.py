#!/usr/bin/env python3
"""Writes tools/salaf/bio/265_abu_tayyah.json (Siyar row 1000)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1000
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
 P('ابو التیاح یزید بن حمید ضبعی بصری کو امام ذہبی نے امام اور حجت لکھا ہے۔ شعبہ کہتے ہیں: ہم انہیں ابو حماد کی کنیت سے پکارتے تھے، اور مجھے پہنچا ہے کہ بچپن میں انہیں ابو التیاح کہا جاتا تھا۔',[0,5])),
part('اساتذہ اور شاگرد',
 P('انہوں نے انس بن مالک، عبداللہ بن حارث بن نوفل، مطرف بن شخیر، ابو عثمان نہدی، ابو مجلز، موسیٰ بن سلمہ بن محبق، حمران بن ابان، ابن ابی ملیکہ، مغیرہ بن سبیع، ابو زرعہ بجلی، زہدم جرمی، حسن بصری اور دوسرے حضرات سے روایت کی۔',[1]),
 P('ان سے سعید بن ابی عروبہ، شعبہ، ہمام، حماد بن سلمہ، عبداللہ بن شوذب، مثنیٰ بن سعید، ابو ہلال راسبی، حماد بن زید، اسماعیل بن علیہ اور بہت سے دوسرے حضرات نے روایت کی۔',[2])),
part('علماء کی رائے',
 P('امام احمد نے کہا: ثبت ہیں، ثقہ ثقہ۔ ابو حاتم نے کہا: صالح ہیں۔',[3,4]),
 P('ابو ایاس نے کہا: بصرہ میں کوئی ایسا نہیں جس کے عمل جیسا عمل لے کر میں اللہ سے ملنا ابو التیاح سے زیادہ پسند کروں۔',[6])),
part('وفات',
 P('امام مسلم نے کہا: ابو جمرہ اور ابو التیاح سرخس میں فوت ہوئے۔ عمرو بن علی اور ترمذی نے 128 ہجری بتایا، اور ایک قول 130 ہجری کا ہے۔ ہم ان میں سے کسی ایک کو ترجیح نہیں دیتے۔',[7,8,9]))

out=[{'replace':315,'ur':'ابو التیاح یزید بن حمید رحمہ اللہ','ar':'أبو التياح يزيد بن حميد رحمه الله (ت ١٢٨هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/251–252)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/265_abu_tayyah.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
