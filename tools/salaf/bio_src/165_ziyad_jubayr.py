#!/usr/bin/env python3
"""Writes tools/salaf/bio/165_ziyad_jubayr.json (Siyar row 883)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=883
S=segs(row(R));PG=locate(S,25)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 4/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
part('شخصیت کا خلاصہ',
 P('شہرت: زیاد بن جبیر بن حیہ ثقفی رحمہ اللہ؛ علامت (ع)، یعنی چھ کتابوں میں ان کی روایت ہے۔ امام ذہبی نے انہیں بصری اور حجت لکھا۔',[0]),
 PT('تاریخ الاسلام میں امام ذہبی نے لکھا: زیاد بن جبیر بن حیہ ثقفی بصری۔',7,'82–85'))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے اپنے والد، سیدنا سعد، سیدنا مغیرہ بن شعبہ اور سیدنا ابن عمر رضی اللہ عنہم سے روایت کی۔',[1]),
 P('ان سے ابن عون، یونس بن عبید اور مبارک بن فضالہ نے روایت کی۔',[2]),
 PT('تاریخ الاسلام میں شاگردوں میں ان کے بھتیجوں سعید اور مغیرہ، جو عبید اللہ بن جبیر کے بیٹے ہیں، کا نام بھی ہے، اور سیدنا سعد سے مراد سیدنا سعد بن ابی وقاص رضی اللہ عنہ ہیں۔',7,'82–85'))
part('علماء کے اقوال',
 P('امام ذہبی نے لکھا: امام نسائی نے ان کی توثیق کی۔',[3]),
 PT('تاریخ الاسلام میں لکھا ہے: نسائی وغیرہ نے ان کی توثیق کی۔',7,'82–85'))
part('وفات',
 P('امام ذہبی نے لکھا: وہ 104 ہجری میں فوت ہوئے۔',[4]))
out=[{'replace':215,'ur':'زیاد بن جبیر ثقفی رحمہ اللہ','ar':'زياد بن جبير الثقفي رحمه الله (ت ١٠٤هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/605)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/165_ziyad_jubayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
