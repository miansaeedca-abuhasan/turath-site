#!/usr/bin/env python3
"""Writes tools/salaf/bio/408_ala_abdurrahman.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1187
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
 P('علاء بن عبدالرحمن بن یعقوب مدنی، ابو شبل رحمہ اللہ، امام، محدث، صدوق، حرقہ (جہینہ کی ایک شاخ) کے آزاد کردہ۔ ان کی روایت مسلم اور سنن اربعہ میں ہے۔ انہوں نے سیدنا انس بن مالک رضی اللہ عنہ، اپنے والد عبدالرحمن (جو سیدنا ابو ہریرہ رضی اللہ عنہ کے شاگرد ہیں)، ابو سائب اور معبد بن کعب بن مالک وغیرہ سے روایت کی۔ ان سے مالک، شعبہ، سفیان، اسماعیل بن جعفر، دراوردی، ابن اسحاق، ابن عیینہ اور دیگر نے روایت کی۔',[0,1,2,3]))
part('اہل علم کی رائے',
 P('امام احمد بن حنبل نے کہا: ثقہ ہیں، میں نے کسی کو انہیں برائی سے یاد کرتے نہیں سنا۔ امام نسائی نے کہا: ان میں کوئی حرج نہیں۔ ابو حاتم نے کہا: میں ان کی کسی حدیث کو منکر نہیں سمجھتا، اور یہ بھی کہا: صالح الحدیث ہیں۔ ابن عدی نے کہا: میں ان کی حدیث میں کوئی حرج نہیں دیکھتا۔',[4,5,6,9,10]),
 P('ابن معین نے کہا: ان کی حدیث حجت نہیں؛ ایک اور موقع پر: قوی نہیں۔ عباس نے کہا: یحییٰ سے سہیل اور علاء کے بارے میں پوچھا گیا تو انہوں نے ان دونوں کو مضبوط قرار نہ دیا۔ عثمان بن سعید نے ابن معین سے نقل کیا: سعید مقبری علاء سے زیادہ ثقہ ہیں، علاء ضعیف ہیں۔',[7,8,11,12]),
 P('امام ذہبی نے لکھا: ان کی حدیث حسن کے درجے سے نیچے نہیں آتی، لیکن جو روایتیں ان پر منکر ٹھہرائی گئیں ان سے بچا جائے۔ ان کی عجیب ترین روایات میں سے وہ ہے جو انہوں نے اپنے والد سے، انہوں نے سیدنا ابو ہریرہ رضی اللہ عنہ سے مرفوعاً روایت کی: جب شعبان آدھا گزر جائے تو روزہ نہ رکھو۔',[13,15]))
part('وفات',
 P('ان کی وفات 138 ہجری میں ہوئی۔',[16]))
out=[{'replace':458,'ur':'علاء بن عبدالرحمن رحمہ اللہ','ar':'العلاء بن عبد الرحمن رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/186–187)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/408_ala_abdurrahman.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
