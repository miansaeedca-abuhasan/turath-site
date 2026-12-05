#!/usr/bin/env python3
"""Writes tools/salaf/bio/433_ashath_abdullah.json (Siyar row 1220)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1220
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
 P('اشعث بن عبداللہ بن جابر ازدی، پھر حُدّانی، بصری، نابینا رحمہ اللہ، جنہیں اشعث بصری، اشعث اعمیٰ، اشعث ازدی اور اشعث حملی بھی کہا جاتا ہے۔ انہوں نے سیدنا انس بن مالک رضی اللہ عنہ سے روایت کی (سنن ابی داؤد میں)، اور حسن، شہر بن حوشب اور محمد بن سیرین سے۔ ان سے ان کے نواسے نصر بن علی جہضمی کبیر (حافظ نصر بن علی کے دادا)، معمر، شعبہ، یحییٰ بن سعید، انصاری اور دیگر نے روایت کی۔',[0,1,2,3,4,5]),
 P('وہ بصرہ کے علماء میں سے تھے، جیسے اشعث حمرانی۔ امام ذہبی نے لکھا: وہ صالح الحدیث ہیں۔ نسائی اور دیگر نے ان کی توثیق کی۔ ان کی حدیث میں وہم ہے اور عقیلی نے انہیں «الضعفاء» میں ذکر کیا ہے۔ دارقطنی نے کہا: ان سے اعتبار کیا جاتا ہے (یعنی تائید میں لی جاتی ہے)۔',[6,7,8,9,10]))
out=[{'replace':483,'ur':'اشعث بن عبداللہ اعمیٰ رحمہ اللہ','ar':'أشعث بن عبد الله الأعمى رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/274–275)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/433_ashath_abdullah.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
