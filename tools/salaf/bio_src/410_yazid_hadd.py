#!/usr/bin/env python3
"""Writes tools/salaf/bio/410_yazid_hadd.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1189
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
 P('یزید بن عبداللہ بن اسامہ بن ہاد لیثی مدنی، ابو عبداللہ رحمہ اللہ، امام، حافظ، حجت؛ شداد بن ہاد کے چچا زاد کے بیٹے۔ دونوں پاؤں سے لنگڑے تھے۔ ان کا شمار صغار تابعین میں ہے۔ ان کی روایت صحاح ستہ میں ہے۔',[0,1,2]),
 P('انہوں نے عمیر مولیٰ آبی اللحم (جنہیں صحبت حاصل ہے)، ثعلبہ بن ابی مالک قرظی (جنہیں رؤیت حاصل ہے)، محمد بن کعب قرظی، عمارہ بن خزیمہ بن ثابت، محمد بن ابراہیم تیمی، ابو مرہ مولیٰ ام ہانی، معاذ بن رفاعہ بن رافع، نافع عمری، محمد بن منکدر، ابن شہاب، عمرو بن شعیب، محمد بن عمرو بن عطاء، سہیل بن ابی صالح، ابو اسحاق سبیعی اور بہت سوں سے روایت کی۔',[3]),
 P('ان سے یحییٰ بن سعید انصاری (جو ان کے شیوخ میں سے بھی ہیں)، مالک، لیث، نافع بن یزید، عبدالعزیز بن ابی حازم، عبدالعزیز دراوردی، موسیٰ بن سرجس، عمرو بن مالک شرعبی، حیوہ بن شریح، بکر بن مضر، سفیان بن عیینہ، ابو ضمرہ انس بن عیاض اور دیگر نے روایت کی۔',[4]))
part('اہل علم کی رائے',
 P('امام احمد نے کہا: مجھے ان میں کوئی حرج معلوم نہیں۔ امام نسائی نے کہا: ثقہ ہیں۔ ابن معین نے بھی ثقہ کہا۔ ابو حاتم نے کہا: ابن ہاد مجھے عبدالرحمن بن حارث سے زیادہ پسند ہیں، اور وہ اور محمد بن عجلان برابر ہیں؛ اور وہ اپنی ذات میں ثقہ ہیں۔ ابن سعد نے کہا: ثقہ اور کثیر الحدیث تھے۔',[5,6,7,8,9,11]))
part('وفات',
 P('محمد بن سعد نے کہا: ان کی وفات مدینہ میں 139 ہجری میں ہوئی۔',[10]))
out=[{'replace':460,'ur':'یزید بن عبداللہ بن ہاد لیثی رحمہ اللہ','ar':'يزيد بن عبد الله بن الهاد الليثي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/188–189)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/410_yazid_hadd.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
