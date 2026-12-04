#!/usr/bin/env python3
"""Writes tools/salaf/bio/161_dahhak_mishriqi.json (Siyar row 879)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=879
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
 P('شہرت: ضحاک مشرقی رحمہ اللہ؛ علامت (خ، م)، یعنی صحیح بخاری اور صحیح مسلم میں ان کی روایت ہے۔',[0]),
 PT('تاریخ الاسلام میں امام ذہبی نے لکھا: وہ ابو سعید کوفی ہیں، «مشرق» ہمدان کی ایک شاخ ہے۔ ان کے والد کا نام شراحیل بتایا گیا ہے، اور ایک قول ہے شرحبیل۔',7,'111–114'))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے سیدنا ابو سعید خدری رضی اللہ عنہ سے روایت کی۔',[0]),
 PT('تاریخ الاسلام میں ہے: ان سے حبیب بن ابی ثابت، زہری، اعمش اور دوسروں نے روایت کی۔',7,'111–114'))
part('حدیث میں مقام',
 P('امام ذہبی نے لکھا: ان کی حدیث صحیح بخاری اور صحیح مسلم میں ہے۔',[1]),
 P('سیر اعلام النبلاء اور تاریخ الاسلام میں ان کی وفات کا کوئی سال یا کسی عالم کا جرح و تعدیل کا قول نہیں ملا؛ ہم اپنی طرف سے کچھ نہیں لکھتے۔',[1]))
out=[{'replace':211,'ur':'ضحاک مشرقی رحمہ اللہ','ar':'الضحاك المشرقي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/604)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/161_dahhak_mishriqi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
