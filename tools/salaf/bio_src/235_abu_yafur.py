#!/usr/bin/env python3
"""Writes tools/salaf/bio/235_abu_yafur.json (Siyar row 970)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=970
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
 P('شہرت: ابو یعفور واقد عبدی، کوفی؛ امام ذہبی نے انہیں ثقہ تابعین میں سے لکھا۔ ان کا نام واقد ہے، اور کہا گیا: وقدان؛ وہ ابو یعفور کبیر ہیں۔ سیر کے متن میں ان کے نام کے ساتھ «ع» کی علامت ہے، یعنی چھ کتابوں میں ان کی روایات ہیں۔',[0,1,2,3]),
 PS('ابن سعد نے لکھا: ان کا نام واقد بن وقدان تھا، اور وہ ثقہ تھے ان شاء اللہ۔',8,467))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عمر، انس بن مالک، عبد اللہ بن ابی اوفیٰ رضی اللہ عنہم اور مصعب بن سعد سے روایت کی۔',[4]),
 P('ان سے شعبہ، اسرائیل، ثوری، ابو الاحوص، ان کے بیٹے یونس بن ابی یعفور، سفیان بن عیینہ اور دوسروں نے روایت کی۔',[5]))
part('علماء کے اقوال اور وفات',
 P('امام ذہبی نے کہا: ایک سے زیادہ اہل علم نے انہیں ثقہ کہا۔ ہمیں ان کی وفات کا سال نہیں ملا۔',[6]),
 PS('ابن عیینہ نے کہا: ابو یعفور نے مجھ سے کہا: کوفہ میں مجھ سے بڑا کوئی آدمی باقی نہیں رہا۔ اور محمد بن بشر عبدی نے کہا: میں نے ابو یعفور کو دیکھا، ان کی نماز کی جگہ یہیں تھی۔',8,467))
out=[{'replace':285,'ur':'ابو یعفور واقد عبدی رحمہ اللہ','ar':'أبو يعفور واقد العبدي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/214)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/235_abu_yafur.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
