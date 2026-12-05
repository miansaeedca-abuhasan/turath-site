#!/usr/bin/env python3
"""Writes tools/salaf/bio/379_habib_ajami.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1155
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
 P('حبیب عجمی، ابو محمد بصری رحمہ اللہ، اہل بصرہ کے زاہد اور عبادت گزار۔ ان کی روایت امام بخاری کی «الادب المفرد» میں ہے۔',[0]),
 P('انہوں نے حسن بصری، شہر بن حوشب اور فرزدق سے تھوڑی سی روایت کی۔ ان سے حماد بن سلمہ، ابو عوانہ، جعفر بن سلیمان، داؤد طائی، معتمر بن سلیمان اور دیگر نے روایت کی۔',[1,2]))
part('زہد و عبادت',
 P('امام ذہبی لکھتے ہیں کہ وہ مجاب الدعوات تھے، ان سے کرامات اور احوال منقول ہیں۔ ان کے پاس مال تھا، پھر حسن بصری کی نصیحت ان کے دل میں اتری تو انہوں نے چالیس ہزار صدقہ کر دیے، تھوڑے پر قناعت کی اور موت آنے تک اللہ کی عبادت کرتے رہے۔',[3]),
 P('ضمرہ بن ربیعہ نے سری بن یحییٰ سے نقل کیا: حبیب کو بصرہ میں یوم الترویہ کے دن دیکھا جاتا تھا اور اگلے دن عرفہ میں بھی دکھائی دیتے تھے۔ ہم اس سند پر حکم نہیں لکھتے۔',[4]),
 P('امام ذہبی نے لکھا کہ میں نے ان کی مزید خبریں «تاریخ الاسلام» میں ذکر کی ہیں، اور ابن عساکر نے بھی اپنی تاریخ میں انہیں ذکر کیا ہے۔',[5,6]))
out=[{'replace':429,'ur':'حبیب عجمی رحمہ اللہ','ar':'حبيب العجمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/143–144)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/379_habib_ajami.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
