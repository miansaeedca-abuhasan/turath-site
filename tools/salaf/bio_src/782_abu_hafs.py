#!/usr/bin/env python3
"""Writes tools/salaf/bio/782_abu_hafs.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1827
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
 P('شہرت: فقیہ، علامہ، ماوراء النہر کے شیخ، فقیہ مشرق، ابو حفص احمد بن حفص بخاری حنفی رحمہ اللہ؛ بخارا کے مفتی ابو عبد اللہ محمد بن احمد بن حفص کے والد۔ ان کی ولادت 150 ہجری میں ہوئی۔',[0,9]),
 P('انہوں نے سفر کیا اور ایک مدت محمد بن الحسن کے ساتھ رہے اور رائے (فقہ) میں مہارت پائی۔ انہوں نے وکیع بن جراح، ابو اسامہ، ہشیم بن بشیر اور جریر بن عبد الحمید سے سنا۔ امام ذہبی نے لکھا کہ ان سے روایت کم ملتی ہے۔',[1,2,10])),
part('ان کے بارے میں واقعات',
 P('محمد بن ابی رجاء بخاری نے کہا: میں نے احمد بن حفص کو کہتے سنا: میں نے نبی صلی اللہ علیہ وسلم کو خواب میں دیکھا، ان پر قمیص تھی، اور ان کے پہلو میں ایک عورت رو رہی تھی۔ آپ نے اس سے فرمایا: مت رو، جب میں فوت ہو جاؤں تو رونا۔ مجھے کوئی تعبیر بتانے والا نہ ملا یہاں تک کہ بخاری کے والد اسماعیل نے مجھ سے کہا: سنت اس کے بعد بھی قائم ہے۔',[3,4]),
 P('لیث بن نصر شاعر نے کہا: ہم نے حدیث «ہر سو سال کے سر پر ایسا شخص ہوتا ہے جو زمانے کا نشان بننے کے لائق ہو» کا ذکر کیا۔ میں نے ابو حفص احمد بن حفص سے شروع کیا اور کہا: وہ اپنی فقہ، ورع اور عمل میں اس کے لائق ہیں۔ پھر محمد بن اسماعیل بخاری کا ذکر کیا کہ وہ حدیث اور اس کے طرق کی معرفت میں لائق ہیں۔ (تیسرے کے ذکر میں احمد بن اسحاق سرماری کا قول ہے؛ اس کا ترجمہ ہم نے نہیں لیا۔) لوگوں نے کہا: ہاں۔',[5,6,8])),
part('وفات',
 P('ابو حفص بخارا میں محرم 217 ہجری میں فوت ہوئے۔',[12])),
out=[{'replace':845,'ur':'ابو حفص احمد بن حفص بخاری رحمہ اللہ','ar':'أبو حفص أحمد بن حفص البخاري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/782_abu_hafs.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
