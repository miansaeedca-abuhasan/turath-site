#!/usr/bin/env python3
"""Writes tools/salaf/bio/795_uthman_haytham.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1853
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
 P('شہرت: عثمان بن ہیثم بن جہم بن عیسیٰ عصری بصری، اپنے وقت کے مسند اور بصرہ کی جامع مسجد کے مؤذن رحمہ اللہ۔ وہ صحابی رسول اشج عبد القیس منذر عصری رضی اللہ عنہ کے پوتے کی نسل سے تھے۔',[0]),
 P('ان کی ولادت 120 ہجری کے کچھ سال بعد ہوئی۔ انہوں نے عوف اعرابی، ابن جریج، ہشام بن حسان، رؤبہ بن عجاج، جعفر بن زبیر، مبارک بن فضالہ، شعبہ اور ایک جماعت سے سماع کیا۔',[1,2]),
 P('ان سے امام بخاری نے اپنی صحیح میں روایت کی اور وہ ان کے بڑے شیوخ میں سے ہیں، نیز محمد بن یحییٰ ذہلی، اسید بن عاصم، حارث بن محمد تمیمی، ابو مسلم کجی، محمد بن عثمان ذراع، محمد بن زکریا اصبہانی اور بہت سے لوگوں نے روایت کی، جن میں آخری ابو خلیفہ جمحی ہیں۔',[3])),
part('جرح و تعدیل',
 P('ابو حاتم نے کہا: صدوق ہیں، البتہ آخر عمر میں انہیں تلقین کی جاتی تھی۔',[4]),
 P('امام ذہبی نے کہا: اس کا مطلب یہ ہے کہ وہ حدیث بیان کرتے تو اس میں رک جاتے اور غلطی کرتے، لوگ انہیں ٹوک دیتے تو وہ مان لیتے۔ ایسا شخص مرتبہ حفظ سے کچھ نیچے ہو جاتا ہے، کیونکہ ممکن ہے جس بات پر انہیں ٹوکا گیا اس میں کچھ اضافہ یا معمولی تبدیلی ہو، واللہ اعلم۔',[5,6])),
part('وفات',
 P('ابو داؤد نے کہا: ان کی وفات 11 رجب 220 ہجری کو ہوئی۔ امام ذہبی نے فرمایا: ان کی وفات دوسری صدی کے عشرے میں ہوئی (متن کی عبارت اسی طرح چھپی ہے، ہم نے کوئی دوسرا سال اختیار نہیں کیا)۔',[7,8])),
out=[{'replace':858,'ur':'عثمان بن ہیثم بصری مؤذن رحمہ اللہ','ar':'عثمان بن الهيثم المؤذن البصري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/795_uthman_haytham.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
