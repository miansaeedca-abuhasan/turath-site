#!/usr/bin/env python3
"""Writes tools/salaf/bio/706_ghazi_qays.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1685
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
 P('شہرت: ابو محمد غازی بن قیس اندلسی رحمہ اللہ؛ امام، اندلس کے شیخ، مقری۔ وہ بنو امیہ کے موالی میں سے تھے۔ قاضی عیاض نے کہا: وہ اہل افریقیہ میں سے تھے؛ دانی نے کہا: وہ قرطبی ہیں۔',[0,4,8,9]),
 P('انہوں نے سفر کیا اور ابن جریج، ابن ابی ذئب، اوزاعی، مالک اور نافع بن ابی نعیم سے علم لیا اور نافع پر قراءت پڑھی؛ انہوں نے موطا حفظ کی۔ ان سے عبد الملک بن حبیب، اصبغ بن خلیل، عثمان بن ایوب اور ان کے بیٹے عبد اللہ بن الغازی وغیرہ نے روایت کی۔',[1,2,3]),
 P('ابو عمرو دانی نے کہا: انہوں نے نافع پر پڑھا، ان کی اختیار کردہ قراءت کو ضبط کیا اور وہ پہلے شخص ہیں جو نافع کی قراءت اور موطا مالک کو اندلس لے کر آئے۔ انہوں نے کہا: میں نے اپنا یہ مصحف نافع کے مصحف سے تیرہ مرتبہ ملایا۔',[5,6]),
 P('ان سے قراءت ان کے بیٹے عبد اللہ نے روایت کی، جو نیک امام، عبادت گزار، تہجد گزار، مستجاب الدعوات اور مصحف کے رسم کے ماہر تھے؛ وہ کہتے تھے: میں نے بالغ ہونے کے بعد کبھی جھوٹ نہیں بولا۔',[7]))
part('ان کا قول اور وفات',
 P('اصبغ بن خلیل نے بیان کیا کہ انہوں نے غازی کو کہتے سنا: اللہ کی قسم! میں نے غسل کرنے (بالغ ہونے) کے بعد کبھی جھوٹ نہیں بولا؛ اور اگر عمر بن عبد العزیز نے یہ نہ کہا ہوتا تو میں یہ نہ کہتا۔',[10]),
 P('امام ذہبی نے لکھا: غازی کی وفات 199 ہجری میں ہوئی۔',[11]))
out=[{'replace':763,'ur':'غازی بن قیس اندلسی رحمہ اللہ','ar':'الغازي بن قيس الأندلسي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/706_ghazi_qays.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
