#!/usr/bin/env python3
"""Writes tools/salaf/bio/784_munabbih.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1829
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
 P('شہرت: منبّہ بن عثمان دمشقی، لخمی، معمّر محدث، انہوں نے مکحول کا زمانہ پایا۔ ابن زبر نے کہا: ان کی ولادت 113 ہجری میں ہوئی؛ اور ابو زرعہ نصری نے ان سے سنا: میں جراح حکمی کے سال، یعنی 112 ہجری میں، پیٹ میں تھا۔',[0,3,4]),
 P('انہوں نے ثور بن یزید، عروہ بن رویم، خلید بن دعلج، ارطاۃ بن منذر، اوزاعی، عمر بن زید، وضین بن عطاء، ولید زبیدی، موسیٰ بن جابان اور مالک بن انس سے روایت کی۔',[1]),
 P('ان سے ان کے بیٹے حمید، ہشام بن عمار، احمد بن ابی الحواری، محمد بن مصفیٰ، ہارون بن محمد بن بکار اور دوسروں نے روایت کی۔',[2])),
part('علماء کے اقوال',
 P('ابو حاتم رازی نے کہا: وہ صدوق تھے۔ ابو زرعہ نے کہا: میں ان سے 212 ہجری میں ملا اور وہ اس کے تھوڑا ہی بعد فوت ہو گئے۔',[5,6]),
 P('امام ذہبی نے کہا: کتب ستہ، موطا اور مسند احمد میں ان کی کوئی روایت نہیں، اور وہ سو سال تک پہنچنے والے ثقہ راویوں میں شمار ہوتے ہیں۔',[7])),
out=[{'replace':847,'ur':'منبّہ بن عثمان دمشقی رحمہ اللہ','ar':'منبه بن عثمان الدمشقي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/784_munabbih.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
