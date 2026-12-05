#!/usr/bin/env python3
"""Writes tools/salaf/bio/341_asim_ahwal.json (Siyar row 1111)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1111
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
part('شخصیت کا خلاصہ',
 P('اسحاق بن عبداللہ، صحابی رسول سیدنا ابو طلحہ زید بن سہل انصاری رضی اللہ عنہ کے بھتیجے، خزرجی، نجاری، مدنی، فقیہ، رحمہ اللہ۔ ان کے نام کے ساتھ ’’ع‘‘ کی علامت ہے، یعنی چھے کتب کے مؤلفین نے ان سے روایت لی۔ امام ذہبی نے انہیں ثقہ لوگوں میں سے ایک لکھا ہے۔',[0,8]),
 P('ان کے والد عبداللہ کو نبی صلی اللہ علیہ وسلم نے گھٹی دی تھی؛ انہیں ان کے بھائی سیدنا انس رضی اللہ عنہ آپ صلی اللہ علیہ وسلم کے پاس لے کر گئے تھے۔ دونوں بھائیوں کی والدہ سیدہ ام سلیم رضی اللہ عنہا تھیں۔',[4,5]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے چچا سیدنا انس بن مالک رضی اللہ عنہ، ابو مرہ مولیٰ عقیل، طفیل بن ابی، سعید بن یسار اور ایک جماعت سے سنا۔',[1]),
 P('ان سے عکرمہ بن عمار، ہمام بن یحییٰ، مالک، ابن عیینہ اور ایک جماعت نے روایت کی۔',[2]))
part('علماء کے اقوال',
 P('امام مالک ان کی تعریف کیا کرتے تھے اور ان پر کسی کو مقدم نہیں کرتے تھے۔',[3]))
part('وفات',
 P('اسحاق 132 ہجری میں فوت ہوئے۔ ایک قول ہے کہ 134 ہجری میں۔ ہم ان دونوں اقوال میں سے کسی کو ترجیح نہیں دیتے۔',[6,7]),
 P('امام ذہبی نے مزید لکھا کہ مسلم نے ان کے والد عبداللہ کی روایت بھی لی ہے جو اپنے بیٹے اور اپنے بھائی انس رضی اللہ عنہ سے روایت کرتے ہیں۔ ان کے والد سے ابو طوالہ اور سلیمان مولیٰ حسن بن علی نے روایت کی، اور وہ ولید بن عبدالملک کی خلافت میں تقریباً اسی سال کی عمر میں فوت ہوئے۔',[9,10,11]))
out=[{'replace':395,'ur':'اسحاق بن عبداللہ بن ابی طلحہ رحمہ اللہ','ar':'إسحاق بن عبد الله بن أبي طلحة رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/33–34)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/345_ishaq_talha.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
