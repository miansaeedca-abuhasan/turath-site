#!/usr/bin/env python3
"""Writes tools/salaf/bio/687_abu_tumayla.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1641
S=segs(row(R));PG=locate(S)
def fn(sg):
    ps=sorted({PG[i][1] for i in sg});runs=[]
    for p in ps:
        if runs and p==runs[-1][1]+1: runs[-1][1]=p
        else: runs.append([p,p])
    return '{{سیر اعلام النبلاء، امام ذہبی، %d/%s}}'%(PG[sg[0]][0],'، '.join(str(a) if a==b else '%d–%d'%(a,b) for a,b in runs))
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
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
vol=PG[0][0]
part('شخصیت کا خلاصہ',
 P('شہرت: ابو تمیلہ یحییٰ بن واضح مروزی رحمہ اللہ؛ حافظ، مرو کے محدث (فضل بن موسیٰ سیدانی کے ساتھ)۔',[0,8]),
 P('انہوں نے محمد بن اسحاق، موسیٰ بن عبیدہ، حسین بن واقد مروزی، ابو طیبہ عبد اللہ بن مسلم اور دوسروں سے روایت کی؛ ان سے احمد بن حنبل، ابن راہویہ، سعید جرمی، زیاد بن ایوب، محمد بن عمرو زنیج وغیرہ نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال',
 P('ابن معین نے کہا: ثقہ۔ امام احمد نے کہا: ہم نے ہشیم کے دروازے پر ان سے لکھا، ان میں کوئی حرج نہیں ان شاء اللہ۔',[3,4]),
 P('امام ذہبی نے کہا: ابو حاتم کو وہم ہوا جنہوں نے نقل کیا کہ بخاری نے ابو تمیلہ پر کلام کیا؛ ابن الجوزی بھی اسی پر چلے، حالانکہ امام بخاری کی «الضعفاء» (کبیر و صغیر) میں ان کا ذکر نہیں اور امام بخاری نے ان سے احتجاج بھی کیا ہے۔',[5,6,7,8]))
part('وفات',
 P('امام ذہبی نے کہا: وہ 190 ہجری سے کچھ اوپر (نیف و تسعین ومائہ) کے سال میں فوت ہوئے۔',[9]))
out=[{'replace':744,'ur':'ابو تمیلہ یحییٰ بن واضح مروزی رحمہ اللہ','ar':'أبو تميلة يحيى بن واضح المروزي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/687_abu_tumayla.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
