#!/usr/bin/env python3
"""Writes tools/salaf/bio/477_abu_shuja.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1269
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
 P('ابو شجاع سعید بن یزید حمیری قتبانی، اسکندری رحمہ اللہ۔ امام ذہبی نے انہیں امام، قدوہ اور اپنے وقت کی برکت لکھا ہے، اور کہا کہ وہ فتویٰ دینے والے علماء میں سے تھے۔',[0,3]),
 P('انہوں نے اعرج، حارث بن یزید، دراج واعظ، خالد بن ابی عمران اور دیگر سے روایت کی؛ ان سے ابو غسان محمد بن مطرف، لیث بن سعد، ابن مبارک، ابو زرارہ لیث بن عاصم قتبانی اور دیگر نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل اور ایک جماعت نے ان کی توثیق کی۔ ابو داود نے کہا: ان کا بڑا مقام تھا۔ حافظ ابن یونس نے کہا: وہ محنت سے عبادت کرنے والوں میں سے تھے۔',[4,5,7]),
 P('لیث بن عاصم نے کہا: میں نے انہیں دیکھا کہ جب صبح کرتے تو لمبے تہجد کی وجہ سے اپنی پنڈلی پر سن (کتان کا ریشہ) اور السی کے بیج باندھتے تھے۔',[6]))
part('وفات',
 P('ان کی وفات اسکندریہ میں 154 ہجری میں ہوئی؛ اسی سال ابو عمرو بن علاء، جعفر بن برقان، عبدالرحمن بن یزید بن جابر، قرہ بن خالد اور حکم بن ابان بھی فوت ہوئے۔',[8,9]))
out=[{'replace':527,'ur':'ابو شجاع قتبانی سعید بن یزید رحمہ اللہ','ar':'أبو شجاع القتباني سعيد بن يزيد رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/410–411)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/477_abu_shuja.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
