#!/usr/bin/env python3
"""Writes tools/salaf/bio/732_jafar_awn.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1746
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
 P('شہرت: ابو عون جعفر بن عون بن جعفر مخزومی عمری، امام، حافظ، کوفہ کے محدث رحمہ اللہ۔ ان کی پیدائش 110 کے عشرے (بِضع عَشرۃ و مائۃ) میں ہوئی۔',[0,1]),
 P('انہوں نے ہشام بن عروہ، یحییٰ بن سعید انصاری، اعمش، اسماعیل بن ابی خالد، ابو عمیس عتبہ بن عبد اللہ، ابو حنیفہ، مسعر اور دوسروں سے سنا۔ ان سے اسحاق بن راہویہ، اسحاق کوسج، ابو اسحاق جوزجانی، احمد بن فرات، عبد بن حمید، ابراہیم بن عبد اللہ عبسی قصار اور دوسروں نے روایت کی۔',[2,3]))
part('ائمہ کے اقوال اور وفات',
 P('ابو حاتم نے کہا: صدوق۔ امام احمد بن حنبل نے کہا: نیک آدمی، ان میں کوئی حرج نہیں۔',[4,5]),
 P('محمد بن عبد الوہاب نے (جو جعفر سے بہت روایت کرنے والوں میں ہیں) کہا: مجھ سے امام احمد نے پوچھا: کہاں کا ارادہ ہے؟ میں نے کہا: کوفہ۔ انہوں نے کہا: ابن عون (یعنی جعفر بن عون) کو لازم پکڑنا۔',[6,7]),
 P('بعض نے کہا کہ جعفر بن عون 207 ہجری کے شروع میں حج سے لوٹتے ہوئے فوت ہوئے اور ان کی عمر نوّے سے کچھ اوپر تھی۔',[8]))
out=[{'replace':791,'ur':'جعفر بن عون مخزومی رحمہ اللہ','ar':'جعفر بن عون المخزومي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/732_jafar_awn.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
