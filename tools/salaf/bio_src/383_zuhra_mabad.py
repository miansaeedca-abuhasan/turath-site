#!/usr/bin/env python3
"""Writes tools/salaf/bio/383_zuhra_mabad.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1159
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
 P('زہرہ بن معبد بن عبداللہ تیمی مدنی، ابو عقیل قرشی رحمہ اللہ، امام، اسکندریہ میں مقیم رہے۔ ان کی روایت بخاری اور سنن اربعہ میں ہے۔',[0]),
 P('انہوں نے اپنے دادا، صحابی سیدنا عبداللہ رضی اللہ عنہ، نیز ابن عمر، ابن زبیر اور سعید بن مسیب سے روایت کی۔ ان سے حیوہ بن شریح، سعید بن ابی ایوب، لیث، ابن لہیعہ اور رشدین بن سعد نے روایت کی۔',[1,2,3]))
part('اہل علم کی رائے',
 P('امام ذہبی نے انہیں اللہ کے نیک بندوں میں لکھا۔ دارمی نے کہا: لوگوں کا گمان ہے کہ وہ ابدال میں سے تھے۔ ابو حاتم اور دیگر نے کہا: ان میں کوئی حرج نہیں۔ امام نسائی نے کہا: ثقہ ہیں، ان کے دادا کو صحبت حاصل ہے۔',[4,5,6,7]))
part('اقوال و حالات',
 P('حیوہ نے بیان کیا کہ زہرہ بن معبد نے کہا: عمر بن عبدالعزیز نے مجھ سے پوچھا: کہاں رہتے ہو؟ میں نے کہا: فسطاط میں۔ انہوں نے فرمایا: تم اس ناپسندیدہ بدبودار جگہ میں رہتے ہو اور پاکیزہ جگہ اسکندریہ چھوڑ دیتے ہو؟ وہاں تم دنیا بھی جمع کرو گے اور پاکیزہ آخرت بھی؛ میری خواہش ہے کہ میری قبر وہاں ہوتی۔ ہم اس سند پر حکم نہیں لکھتے۔ ضمام بن اسماعیل نے بھی زہرہ سے اسی طرح روایت کیا۔',[8,9,10]))
part('وفات',
 P('ان کی وفات 135 ہجری میں ہوئی؛ ایک قول ہے کہ 137 ہجری میں، اور وہ بوڑھے ہو چکے تھے۔ ہم ان میں سے کسی ایک قول کو ترجیح نہیں دیتے۔',[11,12]))
out=[{'replace':433,'ur':'زہرہ بن معبد تیمی رحمہ اللہ','ar':'زهرة بن معبد التيمي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/147–148)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/383_zuhra_mabad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
