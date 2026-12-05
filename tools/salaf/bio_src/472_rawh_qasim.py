#!/usr/bin/env python3
"""Writes tools/salaf/bio/472_rawh_qasim.json (Siyar row 1265)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1265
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
 P('روح بن قاسم، ابو غیاث تمیمی، پھر عنبری بصری رحمہ اللہ۔ امام ذہبی نے انہیں حافظ اور حجت لکھا ہے۔',[0]),
 P('انہوں نے عمرو بن دینار، محمد بن منکدر، قتادہ بن دعامہ، منصور بن معتمر، ابن طاؤس اور ان کے طبقے سے حدیث بیان کی۔ ان سے ان کے شاگرد یزید بن زریع، محمد بن اسحاق (جو ان سے بڑے تھے)، اسماعیل بن علیہ، محمد بن سواء، عبدالوہاب بن عطاء اور دیگر نے روایت کی۔',[1,2]),
 P('وہ ادھیڑ عمر میں فوت ہو گئے، اور ان کی تقریباً ایک سو پچاس احادیث ہیں۔ ابو حاتم اور دوسرے لوگوں نے ان کی توثیق کی۔',[3,4,5]))
part('وفات',
 P('امام ذہبی نے لکھا: میرا خیال ہے کہ وہ محمد بن اسحاق سے پہلے، منصور کی خلافت میں تقریباً 150 ہجری کے آس پاس فوت ہوئے۔',[6]))
out=[{'replace':524,'ur':'روح بن قاسم تمیمی رحمہ اللہ','ar':'روح بن القاسم التميمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/404)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/472_rawh_qasim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
