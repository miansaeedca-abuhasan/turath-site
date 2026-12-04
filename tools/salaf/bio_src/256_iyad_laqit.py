#!/usr/bin/env python3
"""Writes tools/salaf/bio/256_iyad_laqit.json (Siyar row 991)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=991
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
 P('ایاد بن لقیط سدوسی کوفی تھے۔ امام ذہبی نے انہیں علماء تابعین اور ان کے ثقہ راویوں میں سے لکھا ہے۔ ان کی روایات مسلم، ابو داؤد، ترمذی اور نسائی میں ہیں۔',[0])),
part('اساتذہ اور شاگرد',
 P('انہوں نے براء بن عازب، ابو رمثہ بلوی، براء بن قیس، حارث بن حسان بکری اور یزید بن معاویہ عامری بکائی رضی اللہ عنہم سے روایت کی؛ امام ذہبی کے مطابق ان میں سے بعض کو صحبت حاصل ہے۔',[1]),
 P('ان سے ان کے بیٹے عبیداللہ بن ایاد، عبدالملک بن عمیر (جو ان کے ہم عصر تھے)، مسعر بن کدام، سفیان ثوری، قیس بن ربیع اور دوسرے حضرات نے روایت کی۔',[2])),
part('علماء کی رائے اور وفات',
 P('یحییٰ بن معین اور نسائی نے انہیں ثقہ قرار دیا، اور ابو حاتم نے "صالح الحدیث" کہا۔',[3,4]),
 P('امام ذہبی کہتے ہیں: ان کی وفات 120 ہجری سے پہلے ہوئی۔ انہوں نے کوئی ایک سال متعین نہیں کیا، اس لیے ہم بھی نہیں کرتے۔',[5]))

out=[{'replace':306,'ur':'ایاد بن لقیط سدوسی رحمہ اللہ','ar':'إياد بن لقيط السدوسي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/244)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/256_iyad_laqit.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
