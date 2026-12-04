#!/usr/bin/env python3
"""Writes tools/salaf/bio/219_ibn_mawhab.json (Siyar row 952)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=952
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
 P('شہرت: ابن موہب، عثمان بن عبد اللہ بن موہب تیمی، مدنی، اعرج؛ کنیت ابو عبد اللہ۔ امام ذہبی نے انہیں «امام» لکھا۔ سیر کے متن میں ان کے نام کے ساتھ «خ، م، ت، س، ق» کی علامت ہے، یعنی بخاری، مسلم، ترمذی، نسائی اور ابن ماجہ میں ان کی روایات ہیں۔ وہ عراق میں رہے۔',[0,1]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو ہریرہ، ام سلمہ، جابر بن سمرہ، ابن عمر اور عبد اللہ بن ابی قتادہ رضی اللہ عنہم سے روایت کی۔',[2]),
 P('ان سے ابو حنیفہ، شعبہ، سفیان، اسرائیل، شیبان، ابو عوانہ اور دوسروں نے روایت کی۔',[3]))
part('علماء کے اقوال اور وفات',
 P('ابن معین اور ان کے علاوہ بعض نے انہیں ثقہ قرار دیا۔',[4]),
 P('امام ذہبی نے لکھا: ان کی وفات 120 ہجری کے بعد ہوئی۔ ابن سعد نے وہم کیا اور ایسی بات کہی جو درست نہیں، یعنی یہ کہ وہ مہدی کی خلافت میں 160 ہجری میں فوت ہوئے۔',[5,6]))
out=[{'replace':269,'ur':'ابن موہب عثمان بن عبد اللہ تیمی رحمہ اللہ','ar':'ابن موهب عثمان بن عبد الله التيمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/187)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/219_ibn_mawhab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
