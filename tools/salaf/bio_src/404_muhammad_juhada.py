#!/usr/bin/env python3
"""Writes tools/salaf/bio/404_muhammad_juhada.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1183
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
 P('محمد بن جحادہ کوفی رحمہ اللہ، ثقہ ائمہ میں سے ایک، فاضل اور نیک لوگوں میں سے۔ ان کی روایت صحاح ستہ میں ہے۔',[0,5]),
 P('انہوں نے سیدنا انس بن مالک رضی اللہ عنہ سے کچھ احادیث روایت کیں مگر وہ یحییٰ بن عقبہ بن ابی عیزار کی روایت سے ہیں۔ انہوں نے اپنے والد، ابو صالح سمان، ابو صالح باذام، عطاء بن ابی رباح، رجاء بن حیوہ، حسن، بکر مزنی، ابو الجوزاء ربعی، عمرو بن دینار، ابو الزبیر، نافع، عمرو بن شعیب، ابو حازم اشجعی، عطیہ عوفی، سلیمان بن بریدہ، طلحہ بن مصرف اور ایک جماعت سے روایت کی۔',[1,2]),
 P('ان سے شعبہ، زہیر بن معاویہ، سفیان بن عیینہ، عبدالوارث، ان کے بیٹے اسماعیل بن محمد، ابو حفص ابار، زیاد بکائی، داؤد بن زبرقان، شریک، عبدالحکیم بن منصور اور بہت سوں نے روایت کی۔ امام طبرانی نے محمد بن جحادہ کی حدیث جمع کی۔',[3,4]))
part('اہل علم کی رائے',
 P('امام احمد بن حنبل اور ابو حاتم رازی نے انہیں ثقہ کہا۔',[5]))
part('وفات',
 P('ان کی وفات مکہ کے راستے میں رمضان 131 ہجری میں ہوئی۔',[6]))
out=[{'replace':454,'ur':'محمد بن جحادہ کوفی رحمہ اللہ','ar':'محمد بن جحادة الكوفي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/174–175)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/404_muhammad_juhada.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
