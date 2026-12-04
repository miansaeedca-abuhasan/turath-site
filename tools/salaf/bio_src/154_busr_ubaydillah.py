#!/usr/bin/env python3
"""Writes tools/salaf/bio/154_busr_ubaydillah.json (Siyar row 868)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=868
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
 P('شہرت: بسر بن عبید اللہ حضرمی رحمہ اللہ؛ علامت (ع)، یعنی چھ کتابوں میں ان کی روایت ہے۔ امام ذہبی نے انہیں فقیہ، شامی، جلیل القدر اور ثقہ لکھا۔',[0]),
 PT('تاریخ الاسلام میں امام ذہبی نے لکھا: وہ حضرمی شامی تھے، اور «ثقہ، جلیل القدر» تھے۔',7,'31–34'))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: وہ سیدنا واثلہ بن اسقع رضی اللہ عنہ، سیدنا رویفع رضی اللہ عنہ اور صحابہ کی ایک جماعت سے روایت کرتے ہیں۔',[1]),
 P('ان سے عبد الرحمن بن یزید بن جابر، ثور بن یزید، زید بن واقد اور ابن زبر نے روایت کی۔',[2]),
 PT('تاریخ الاسلام میں ان کے اساتذہ میں سیدنا رویفع بن ثابت رضی اللہ عنہ اور ابو ادریس خولانی رحمہ اللہ کا بھی نام ہے۔',7,'31–34'))
part('علماء کے اقوال',
 P('ابو مسہر نے کہا: وہ ابو ادریس خولانی کے شاگردوں میں سب سے زیادہ حفظ والے ہیں۔',[3]),
 PT('یہی قول تاریخ الاسلام میں بھی نقل ہے۔',7,'31–34'))
part('وفات',
 P('امام ذہبی نے لکھا: وہ تقریباً 110 ہجری تک زندہ رہے اور دمشق کے علماء میں سے تھے؛ ان کی وفات خلیفہ ہشام بن عبد الملک کے دور میں ہوئی۔ کوئی خاص سال نہیں لکھا۔',[4,5]))
out=[{'replace':204,'ur':'بسر بن عبید اللہ حضرمی رحمہ اللہ','ar':'بسر بن عبيد الله الحضرمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/592)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/154_busr_ubaydillah.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
