#!/usr/bin/env python3
"""Writes tools/salaf/bio/17_abu_tamim.json (Siyar row 659)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=662
S=segs(row(R));PG=locate(S)
def fn(sg):
    ps=sorted({PG[i][1] for i in sg});runs=[]
    for p in ps:
        if runs and p==runs[-1][1]+1: runs[-1][1]=p
        else: runs.append([p,p])
    return '{{سیر اعلام النبلاء، امام ذہبی، %d/%s}}'%(PG[sg[0]][0],'، '.join(str(a) if a==b else '%d–%d'%(a,b) for a,b in runs))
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
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
vol=PG[0][0]
part('شخصیت کا خلاصہ',
 P('شہرت: ابو تمیم جیشانی، نام عبداللہ بن مالک',[0,1]),
 P('نسبت: جیشانی، مصری',[0]),
 P('نسب: عبداللہ بن مالک بن ابی اسحم؛ سیف کے بھائی',[1]),
 P('درجہ: مصر کے ائمہ تابعین میں سے؛ نبی صلی اللہ علیہ وسلم کی حیات میں پیدا ہوئے',[0,2]),
 P('وفات: 77 ہجری (سعید بن عفیر کے قول کے مطابق)',[9]),
 P('رہائش: مصر',[0]))
part('تعارف',
 P('ابو تمیم جیشانی رحمہ اللہ، جن کا نام عبداللہ بن مالک بن ابی اسحم ہے، مصر کے ائمہ تابعین میں سے تھے۔ وہ اور ان کے بھائی سیف نبی صلی اللہ علیہ وسلم کی زندگی میں پیدا ہوئے اور سیدنا عمر رضی اللہ عنہ کے زمانے میں مدینہ آئے۔ انہوں نے سیدنا عمر، سیدنا علی، سیدنا ابو ذر اور سیدنا معاذ بن جبل رضی اللہ عنہم سے حدیث بیان کی اور سیدنا معاذ رضی اللہ عنہ سے قرآن پڑھا۔',[0,1,2,3]))
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا عمر، سیدنا علی، سیدنا ابو ذر اور سیدنا معاذ بن جبل رضی اللہ عنہم سے روایت کی، اور سیدنا معاذ رضی اللہ عنہ سے قرآن پڑھا۔',[3]),
 P('ان سے عبداللہ بن ہبیرہ، کعب بن علقمہ، مرثد بن عبداللہ یزنی، بکر بن سوادہ اور دوسروں نے روایت کی۔',[4]))
part('عبادت',
 P('یزید بن ابی حبیب نے کہا: وہ اہلِ مصر میں سب سے زیادہ عبادت کرنے والوں میں سے تھے۔',[5]))
part('قرآن کی تعلیم',
 P('ابو تمیم جیشانی نے فرمایا: جب نبی صلی اللہ علیہ وسلم نے سیدنا معاذ رضی اللہ عنہ کو یمن بھیجا تو انہوں نے مجھے قرآن پڑھایا۔',[6]),
 P('اعمش نے ابراہیم سے روایت کیا کہ ابن مسعود رضی اللہ عنہ نے فرمایا: معاذ آئے تو نبی صلی اللہ علیہ وسلم نے مجھ سے فرمایا: ’’انہیں پڑھاؤ۔‘‘ میں نے انہیں جو کچھ میرے پاس تھا پڑھایا، پھر میں اور وہ رسول اللہ صلی اللہ علیہ وسلم کے پاس جاتے اور آپ ہمیں پڑھاتے۔',[7,8]))
part('وفات',
 P('سعید بن عفیر نے کہا: ابو تمیم کی وفات 77 ہجری میں ہوئی۔',[9]))
out=[{'replace':68,'ur':'ابو تمیم جیشانی رحمہ اللہ','ar':'أبو تميم الجيشاني رحمه الله (ت ٧٧هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d–%d)'%(vol,PG[0][1],PG[-1][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/17_abu_tamim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
