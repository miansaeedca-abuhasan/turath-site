#!/usr/bin/env python3
"""Writes tools/salaf/bio/341_asim_ahwal.json (Siyar row 1113)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1113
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
part('شخصیت کا خلاصہ',
 P('اسحاق بن سوید بن ہبیرہ تمیمی، بصری، رحمہ اللہ۔ ان کے نام کے ساتھ ’’خ، م، د، س‘‘ کی علامت ہے، یعنی بخاری، مسلم، ابو داود اور نسائی نے ان سے روایت لی۔ امام ذہبی نے انہیں ثقہ لوگوں میں سے ایک لکھا ہے۔',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا ابن عمر رضی اللہ عنہما، معاذہ عدویہ، ابو قتادہ تمیم بن نذیر عدوی، عبدالرحمن بن ابی بکرہ ثقفی اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے دونوں حماد (حماد بن سلمہ اور حماد بن زید)، اسماعیل بن علیہ، علی بن عاصم اور دوسرے لوگوں نے روایت کی۔',[2]))
part('علماء کے اقوال',
 P('امام ذہبی نے لکھا کہ احمد اور ابن معین نے انہیں ثقہ کہا، اور وہ بڑی عمر کے تھے۔',[3]))
part('وفات',
 P('امام ذہبی نے لکھا کہ وہ 131 ہجری میں فوت ہوئے۔',[4]))
out=[{'replace':397,'ur':'اسحاق بن سوید تمیمی رحمہ اللہ','ar':'إسحاق بن سويد التميمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/47)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/347_ishaq_suwayd.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
