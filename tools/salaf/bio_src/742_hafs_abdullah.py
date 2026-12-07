#!/usr/bin/env python3
"""Writes tools/salaf/bio/742_hafs_abdullah.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1760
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
 P('شہرت: ابو عمرو اور ابو سہل حفص بن عبد اللہ بن راشد سلمی، نیشاپور کے قاضی، امام، حافظ، صادق، فقیہ رحمہ اللہ۔ ان کی پیدائش 130 ہجری کے بعد ہوئی۔',[0,1]),
 P('انہوں نے طلب علم کے سفر میں مسعر بن کدام، عثمان بن عطاء خراسانی، سفیان ثوری، اسرائیل، ورقاء بن عمر، محمد بن عبید عرزمی، عبد القدوس اور دوسروں سے سنا۔ ان سے ان کے بیٹے احمد بن حفص، قطن بن ابراہیم، محمد بن یزید محمش، محمد بن عقیل خزاعی، محمد بن عمرو قشمرد، یاسین بن نضر اور دوسروں نے روایت کی؛ ان کے ساتھیوں میں ابو نعیم بھی تھے۔',[2,3,4]))
part('ائمہ کے اقوال اور وفات',
 P('قطن بن ابراہیم نے کہا: میں نے انہیں کہتے سنا: کتنی بری بات ہے کہ محدث شیخ لوگوں کے سامنے بیٹھے اور کتاب سے حدیث بیان کرے! امام ذہبی نے اس پر کہا: یہ عجیب بات ہے، گویا انہوں نے سفر کی دوری اور مشقت کی کثرت کی طرف اشارہ کیا ہے۔',[5,6]),
 P('ابو عوانہ حافظ نے کہا: میں نے محمد بن عقیل کو کہتے سنا: حفص بن عبد اللہ اثر کے مطابق فیصلہ کرتے تھے اور رائے سے ہرگز فیصلہ نہ کرتے تھے۔ کہا گیا ہے کہ وہ بیس سال قاضی رہے۔ نسائی نے کہا: ان میں کوئی حرج نہیں۔',[7,8,9]),
 P('ان کے بیٹے احمد نے کہا: وہ شعبان 209 ہجری کے آخری پانچ دن باقی تھے تو فوت ہوئے۔',[10]))
out=[{'replace':801,'ur':'حفص بن عبداللہ سلمی، قاضیِ نیشاپور رحمہ اللہ','ar':'حفص بن عبد الله السلمي قاضي نيسابور رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/742_hafs_abdullah.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
