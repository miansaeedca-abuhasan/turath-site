#!/usr/bin/env python3
"""Writes tools/salaf/bio/420_ibn_aqil.json (Siyar row 1199)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1199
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
 P('عبداللہ بن محمد بن عقیل بن ابی طالب ہاشمی طالبی مدنی، ابو محمد رحمہ اللہ، امام اور محدث، نبی صلی اللہ علیہ وسلم کے چچا ابو طالب کی اولاد میں سے۔ ان کی والدہ زینب بنت امام علی بن ابی طالب رضی اللہ عنہ تھیں۔',[0,1]),
 P('انہوں نے ابن عمر، جابر بن عبداللہ، انس بن مالک، عبداللہ بن جعفر، اپنے ماموں محمد ابن حنفیہ، علی بن حسین، صحابیہ ربیع بنت معوذ، سعید بن مسیب اور دیگر سے روایت کی۔ ان سے ثوری، زائدہ، فلیح، حماد بن سلمہ، بشر بن مفضل، سفیان بن عیینہ، زہیر بن معاویہ، زہیر بن محمد اور کئی لوگوں نے روایت کی۔',[2,3]))
part('ائمہ کے اقوال',
 P('امام احمد اور دیگر نے ان سے حجت پکڑی۔ ترمذی نے کہا: میں نے محمد (بخاری) کو کہتے سنا: احمد، اسحاق اور حمیدی ان کی حدیث سے حجت پکڑتے تھے، اور بخاری سے یہ بھی نقل ہے: وہ «مقارب الحدیث» ہیں۔',[4,7,8]),
 P('ابو حاتم نے کہا: حدیث میں نرم (لین) ہیں۔ ابن خزیمہ نے کہا: میں ان سے حجت نہیں پکڑتا، ان کے حافظے کی خرابی کی وجہ سے۔ ابن معین نے کہا: ضعیف ہیں۔ فسوی نے کہا: صدوق ہیں، ان کی حدیث میں ضعف ہے۔',[5,6,9,12]),
 P('ابن مدینی نے کہا: مالک نے انہیں اپنی کتابوں میں داخل نہیں کیا، اور یحییٰ بن سعید قطان ان سے روایت نہیں کرتے تھے۔ ایک اور (عالم) نے کہا: وہ عبادت گزار علماء میں سے تھے۔',[10,11]),
 P('امام ذہبی نے کہا: ان کی خبر صحت اور حجت پکڑنے کے درجے تک نہیں پہنچتی۔',[13]))
part('وفات',
 P('خلیفہ اور ابن سعد نے کہا: ابن عقیل کی وفات 140 ہجری کے بعد ہوئی۔',[14]))
out=[{'replace':470,'ur':'ابن عقیل عبداللہ بن محمد رحمہ اللہ','ar':'ابن عقيل عبد الله بن محمد رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/204–205)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/420_ibn_aqil.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
