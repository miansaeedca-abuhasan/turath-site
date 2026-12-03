#!/usr/bin/env python3
"""Writes tools/salaf/bio/52_abdullah_mabad.json (Siyar row 726)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=726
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
 P('شہرت: عبداللہ بن معبد زمانی',[0]),
 P('نسبت: زمانی، بصری',[0]),
 P('علمی مقام: ثقہ، جلیل؛ ان کی روایت صحیح مسلم اور چاروں سنن میں ہے',[0]),
 P('وفات: سنہ 100 ہجری سے پہلے',[3]))
part('تعارف',
 P('عبداللہ بن معبد زمانی بصری رحمہ اللہ کے بارے میں امام ذہبی نے لکھا: بصری، ثقہ، جلیل القدر۔ امام ذہبی نے اپنی کتاب میں ان کے لیے مسلم اور سنن اربعہ کی علامت لکھی ہے۔',[0]))
part('اساتذہ',
 P('انہوں نے سیدنا ابن مسعود، سیدنا ابو ہریرہ اور سیدنا ابو قتادہ رضی اللہ عنہم سے روایت کی۔',[1]))
part('شاگرد',
 P('ان سے ثابت بنانی، قتادہ، غیلان بن جریر اور دوسروں نے روایت کی۔',[2]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ سو ہجری سے پہلے فوت ہوئے؛ مخصوص سال ذکر نہیں کیا۔',[3]))
out=[{'replace':103,'ur':'عبد اللہ بن معبد زمانی رحمہ اللہ','ar':'عبد الله بن معبد الزماني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔ اس شخصیت کا ذکر ہمارے پاس موجود دوسری کتابوں (ابن سعد، حلیۃ الاولیاء، الاصابہ، تاریخ الاسلام) میں نہیں ملا؛ اس لیے مواد صرف سیر اعلام النبلاء سے ہے۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/52_abdullah_mabad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
