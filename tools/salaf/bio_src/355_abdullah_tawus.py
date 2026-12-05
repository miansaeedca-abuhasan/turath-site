#!/usr/bin/env python3
"""Writes tools/salaf/bio/355_abdullah_tawus.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1127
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
 P('عبداللہ بن طاؤس، ابو محمد یمانی رحمہ اللہ۔ امام ذہبی نے انہیں امام، محدث اور ثقہ لکھا ہے۔ انہوں نے اپنے والد (طاؤس) سے سنا اور ان سے بہت روایت کی، اور عکرمہ، عمرو بن شعیب اور عکرمہ بن خالد مخزومی وغیرہ سے بھی سنا۔',[0,1,2]),
 P('انہوں نے صحابہ میں سے کسی سے روایت نہیں لی۔ امام ذہبی کے مطابق ان کی جلد وفات کی وجہ سے انہیں صغار تابعین میں شمار کرنا درست ہے۔',[3]),
 P('ان سے ابن جریج، معمر، ثوری، روح بن قاسم، وہیب بن خالد، سفیان بن عیینہ اور دوسروں نے روایت کی۔',[4]))
part('اہل علم کی رائے',
 P('محدثین نے انہیں ثقہ کہا۔ معمر نے کہا: وہ عربی زبان کے سب سے زیادہ جاننے والوں میں سے اور اخلاق میں سب سے اچھے تھے، ہم نے کسی فقیہ کا بیٹا ان جیسا نہیں دیکھا۔',[5,6]))
part('ایک قصے پر امام ذہبی کی تنبیہ',
 P('قاضی شمس الدین نے طاؤس کے حال میں ذکر کیا کہ منصور نے ابن طاؤس اور مالک بن انس کو بلایا اور ابن طاؤس نے اسے سخت بات کہی۔ امام ذہبی نے لکھا: یہ بات درست نہیں بیٹھتی، کیونکہ ابن طاؤس 132 ہجری میں فوت ہوئے، یعنی منصور کی حکومت سے پہلے، اسی سال آخری اموی خلیفہ مروان قتل ہوا اور سفاح کھڑا ہوا۔ اللہ بہتر جانتا ہے۔',[7,8,9]))
part('وفات',
 P('امام ذہبی کے مذکورہ بیان کے مطابق ان کی وفات 132 ہجری میں ہوئی۔',[9]))
out=[{'replace':405,'ur':'عبداللہ بن طاؤس یمانی رحمہ اللہ','ar':'عبد الله بن طاوس اليماني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/103–104)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/355_abdullah_tawus.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
