#!/usr/bin/env python3
"""Writes tools/salaf/bio/362_ibrahim_maysara.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1136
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
 P('ابراہیم بن میسرہ طائفی رحمہ اللہ۔ امام ذہبی نے انہیں فقیہ اور مکہ کے مقیم لکھا ہے۔ انہوں نے انس بن مالک، عمرو بن شرید، طاؤس اور دوسروں سے روایت کی۔ ان سے شعبہ، ابن جریج، سفیان ثوری اور سفیان بن عیینہ نے روایت کی۔',[0,1,2]),
 P('کہا جاتا ہے کہ وہ عمر بن عبدالعزیز کے پاس وفد بن کر گئے۔ علی بن مدینی نے کہا: ان کی تقریباً ساٹھ احادیث ہیں۔',[5,3]))
part('اہل علم کی رائے',
 P('سفیان (بن عیینہ) نے کہا: مجھے ابراہیم بن میسرہ نے بتایا، اللہ کی قسم! ایسا شخص جس جیسا تمہاری آنکھوں نے نہیں دیکھا۔',[4]),
 P('ابن عیینہ نے کہا: عمرو بن دینار معنی کے ساتھ حدیث بیان کرتے تھے، اور ابراہیم بن میسرہ جیسا سنا ویسا بیان کرتے تھے، وہ فقیہ تھے۔',[6]),
 P('علی بن مدینی نے سفیان سے پوچھا: ابراہیم بن میسرہ کا طاؤس سے حفظ ابن طاؤس کے حفظ کے مقابلے میں کہاں تھا؟ انہوں نے کہا: اگر میں چاہوں تو کہہ دوں کہ میں حفظ میں ابراہیم کو ان (ابن طاؤس) پر مقدم کرتا ہوں۔',[7]),
 P('احمد بن حنبل اور یحییٰ (بن معین) نے کہا: ثقہ۔',[8]))
part('وفات',
 P('علی بن مدینی نے کہا: وہ تقریباً 132 ہجری کے قریب فوت ہوئے۔',[9]))
out=[{'replace':412,'ur':'ابراہیم بن میسرہ طائفی رحمہ اللہ','ar':'إبراهيم بن ميسرة الطائفي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/123–124)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/362_ibrahim_maysara.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
