#!/usr/bin/env python3
"""Writes tools/salaf/bio/810_abdan.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1875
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
 P('شہرت: امام، حافظ، مرو کے محدث، ابو عبد الرحمٰن عبداللہ بن عثمان بن جبلہ ازدی عتکی مروزی، لقب عبدان رحمہ اللہ۔ ان کی ولادت 140 ہجری کے کچھ بعد ہوئی۔',[0,1]),
 P('انہوں نے شعبہ سے ایک حدیث اور اپنے والد کے واسطے سے شعبہ سے بہت کچھ سنا، اور ابو حمزہ سکری، مالک بن انس، عیسیٰ بن عبید، عبداللہ بن مبارک، حماد بن زید، یزید بن زریع اور خراسان، عراق اور حجاز میں بہت سوں سے سماع کیا۔ ان سے امام بخاری نے بہت روایت کی، امام مسلم، ابو داؤد، ترمذی اور نسائی نے ایک واسطے سے، اور احمد بن شبویہ، احمد بن سیار اور دوسروں نے روایت کی۔',[2,3,4,5]),
 P('وہ ثقہ اور مجوّد تھے۔',[6])),
part('اوصاف و اقوال',
 P('احمد بن عبدہ آملی نے کہا: عبدان نے اپنی زندگی میں دس لاکھ درہم صدقہ کیے، اور ابن مبارک کی کتابیں ایک ہی قلم سے لکھیں۔ عبدان نے کہا: جو بھی مجھ سے کوئی حاجت مانگتا میں خود اس کے لیے کھڑا ہوتا، اگر پوری ہو گئی تو ٹھیک، ورنہ اپنے مال سے، پھر بھی نہ ہو تو بھائیوں سے مدد لیتا، پھر بھی نہ ہو تو سلطان سے مدد لیتا۔',[7,8]),
 P('امام احمد بن حنبل سے منقول ہے: اب خراسان میں عبدان کی طرف سفر کے سوا کچھ باقی نہیں رہا۔ حاکم نے کہا: وہ اپنے شہر میں حدیث کے امام تھے، انہوں نے شعبہ سے دس سے کم احادیث سنیں اور ان کی اولاد نہ تھی، ان کے بھائی نے ان کی وراثت پائی۔ ابن طاہر نے انہیں جوزجان کی قضاء پر مقرر کیا، پھر انہوں نے معافی چاہی تو معاف کر دیے گئے۔',[9,10,11])),
part('وفات',
 P('امام ذہبی نے لکھا: عبدان کی وفات شعبان 221 ہجری میں ہوئی، اور ان کی عمر چھہتر برس تھی۔',[20])),
out=[{'replace':873,'ur':'عبدان عبداللہ بن عثمان مروزی رحمہ اللہ','ar':'عبدان عبد الله بن عثمان المروزي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/810_abdan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
