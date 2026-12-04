#!/usr/bin/env python3
"""Writes tools/salaf/bio/182_sulayman_buraydah.json (Siyar row 901)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=901
S=segs(row(R));PG=locate(S,25)
PG=locate(S,25)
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
 P('شہرت: سلیمان بن بریدہ بن حصیب اسلمی رحمہ اللہ، عبد اللہ بن بریدہ کے جڑواں بھائی۔',[0]),
 PS('امام ابن سعد نے لکھا: انہوں نے اپنے والد سے روایت کی۔ وکیع نے کہا: لوگ کہتے ہیں کہ سلیمان بن بریدہ دونوں بھائیوں میں حدیث کے اعتبار سے زیادہ صحیح اور زیادہ قابل اعتماد تھے۔',9,'220'),
 P('امام ذہبی نے لکھا: ابن عیینہ انہیں عبد اللہ بن بریدہ پر فضیلت دیتے تھے۔',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے والد سیدنا بریدہ، ام المومنین سیدہ عائشہ اور سیدنا عمران بن حصین رضی اللہ عنہم سے روایت کی۔',[1]),
 P('ان سے علقمہ بن مرثد، محارب بن دثار، محمد بن جحادہ اور ایک جماعت نے روایت کی۔',[2]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ ثقہ ہیں، 105 ہجری میں فوت ہوئے، اور اس وقت ان کی عمر نوے سال تھی۔',[3]),
 P('ابن حبان کے مطابق وہ مرو میں قاضی ہوتے ہوئے 105 ہجری میں فوت ہوئے اور ان کے بعد ان کے بھائی عبد اللہ بن بریدہ قاضی بنے۔ دونوں کی پیدائش 15 ہجری بتائی گئی ہے، جبکہ امام ذہبی کے اس قول سے عمر نوے سال ہوتی ہے؛ ہم ان کے مابین فیصلہ نہیں کرتے۔',[3]))
out=[{'replace':232,'ur':'سلیمان بن بریدہ اسلمی رحمہ اللہ','ar':'سليمان بن بريدة الأسلمي رحمه الله (ت ١٠٥هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/52–53)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/182_sulayman_buraydah.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
