#!/usr/bin/env python3
"""Writes tools/salaf/bio/163_ibrahim_hunayn.json (Siyar row 881)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=881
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
 P('شہرت: ابراہیم بن عبد اللہ بن حنین مدنی رحمہ اللہ، کنیت ابو اسحاق؛ علامت (ع)، یعنی چھ کتابوں میں ان کی روایت ہے۔',[0]),
 PS('ابن سعد نے ان کے والد عبد اللہ بن حنین کے ذکر میں لکھا: ان کے بیٹے ابراہیم علم کے راویوں میں سے تھے اور ان سے زہری وغیرہ نے روایت لی۔',7,'281'),
 PT('تاریخ الاسلام میں امام ذہبی نے لکھا: ابو اسحاق مدنی، آل عباس کے آزاد کردہ غلام؛ انہوں نے اپنے والد اور سیدنا ابو ہریرہ رضی اللہ عنہ سے روایت کی اور سیدنا علی رضی اللہ عنہ سے مرسل روایت کی۔',7,'22–25'))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے سیدنا علی رضی اللہ عنہ سے مرسل روایت کی، اور سیدنا ابو ہریرہ رضی اللہ عنہ سے حدیث بیان کی۔',[1,2]),
 P('ان سے زید بن اسلم، ابن عجلان، ابن اسحاق، محمد بن عمرو اور کئی دوسروں نے روایت کی۔',[3]),
 PT('تاریخ الاسلام میں شاگردوں میں اسامہ بن زید لیثی کا نام بھی ہے۔',7,'22–25'))
part('علماء کے اقوال',
 P('امام ذہبی نے لکھا: وہ بھی ثقہ ہیں۔',[4]),
 PT('تاریخ الاسلام میں بھی ان کے بارے میں لکھا ہے: «وکان ثقۃ»، یعنی وہ ثقہ تھے۔',7,'22–25'),
 P('امام ذہبی نے ان دونوں، باپ اور بیٹے، کے بارے میں لکھا: ان کی حدیث چھ کتابوں میں ہے اور وہ تھوڑی ہے۔',[6]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ اپنے والد کے تھوڑے عرصے بعد، سو ہجری کے بعد فوت ہوئے؛ کوئی خاص سال انہوں نے نہیں لکھا۔',[5]))
out=[{'replace':213,'ur':'ابراہیم بن عبداللہ بن حنین رحمہ اللہ','ar':'إبراهيم بن عبد الله بن حنين رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/604–605)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/163_ibrahim_hunayn.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
