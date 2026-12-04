#!/usr/bin/env python3
"""Writes tools/salaf/bio/264_abu_tuwala.json (Siyar row 999)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=999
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
 P('ابو طوالہ عبداللہ بن عبدالرحمٰن بن معمر بن حزم انصاری، نجاری، مدنی تھے۔ امام ذہبی نے انہیں امام اور مدینہ کا قاضی لکھا ہے۔ وہ فقیہ، ثقہ، کثرت سے روزہ رکھنے والے، کثرت سے قیام کرنے والے اور نیک آدمی تھے۔',[0,3])),
part('اساتذہ اور شاگرد',
 P('انہوں نے انس رضی اللہ عنہ، عامر بن سعد، ابو یونس (عائشہ رضی اللہ عنہا کے مولیٰ)، ابو الحباب سعید بن یسار اور دوسرے حضرات سے روایت کی۔',[1]),
 P('ان سے مالک، فلیح، سلیمان بن بلال، اسماعیل بن جعفر اور ایک جماعت نے روایت کی۔',[2])),
part('وفات',
 P('ان کی وفات 130 ہجری کے بعد ہوئی۔ امام ذہبی نے کوئی خاص سال متعین نہیں کیا۔',[4]))

out=[{'replace':314,'ur':'ابو طوالہ انصاری رحمہ اللہ','ar':'أبو طوالة الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/251)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/264_abu_tuwala.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
