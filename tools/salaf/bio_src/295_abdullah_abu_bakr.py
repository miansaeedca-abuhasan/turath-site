#!/usr/bin/env python3
"""Writes tools/salaf/bio/295_abdullah_abu_bakr.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1036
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
 P('عبد اللہ بن ابی بکر بن محمد بن عمرو بن حزم انصاری رحمہ اللہ کو امام ذہبی نے امام اور حافظ لکھا ہے؛ ان کی کنیت ابو محمد ہے، وہ «المغازی» کے مصنف اور محمد بن اسحاق کے شیخ تھے، اور ان کے نام کے ساتھ صحاح ستہ کی «ع» کی علامت ہے۔ وہ ابو بکر بن محمد بن عمرو بن حزم کے بیٹے تھے۔',[0]),
 P('امام ذہبی نے ان کے بھائیوں اور اہل علم رشتہ داروں کا بھی ذکر کیا ہے۔',[9])),
part('اساتذہ اور شاگرد',
 P('انہوں نے انس بن مالک، عباد بن تمیم، عروہ بن زبیر، عمرہ، حمید بن نافع اور ایک جماعت سے روایت کی، اور وہ بہت ارسال کرتے تھے۔',[1,2]),
 P('ان سے زہری (جو ان سے بڑے ہیں)، ابن جریج، ابن اسحاق، مالک، فلیح بن سلیمان، سفیان بن عیینہ اور دوسروں نے روایت کی۔',[3])),
part('ائمہ کے اقوال',
 P('امام مالک نے کہا: وہ سچے آدمی اور کثیر الحدیث تھے۔ ابن سعد نے کہا: وہ ثقہ، عالم اور کثیر الحدیث تھے۔',[4,5])),
part('وفات',
 P('امام ذہبی نے لکھا کہ وہ ستر سال زندہ رہے اور ان کی وفات 135 ہجری میں ہوئی؛ اور یہ بھی کہا گیا کہ ان کی وفات 130 ہجری میں ہوئی۔ ہم ان میں سے کسی ایک پر ترجیح کا حکم نہیں لکھتے۔',[6,7,8]))

out=[{'replace':345,'ur':'عبداللہ بن ابی بکر بن محمد بن عمرو بن حزم رحمہ اللہ','ar':'عبد الله بن أبي بكر بن محمد بن عمرو بن حزم رحمه الله (ت ١٣٥هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/314–315)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/295_abdullah_abu_bakr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
