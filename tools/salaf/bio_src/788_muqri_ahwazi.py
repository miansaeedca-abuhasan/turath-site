#!/usr/bin/env python3
"""Writes tools/salaf/bio/788_muqri_ahwazi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1834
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
 P('شہرت: امام، عالم، حافظ، مقرئ، محدث، حجت، شیخ حرم، ابو عبد الرحمن عبد اللہ بن یزید بن عبد الرحمن اہوازی الاصل، بصری پھر مکی، آل عمر بن خطاب کے آزاد کردہ رحمہ اللہ۔ ان کی ولادت تقریباً 120 ہجری میں ہوئی۔',[0,1]),
 P('انہوں نے ابن عون، کہمس بن حسن، ابو حنیفہ، موسیٰ بن علی بن رباح، حیوہ بن شریح، حرملہ بن عمران تجیبی، شعبہ بن حجاج، سعید بن ابی ایوب، عبد الرحمن بن زیاد بن انعم افریقی اور دوسروں سے روایت کی۔',[2]),
 P('ان سے بخاری، احمد بن حنبل، اسحاق، ابو خیثمہ، ابن نمیر، ہارون حمال، حسن بن علی حلوانی، محمد بن یحییٰ ذہلی، عباس دوری اور دوسروں نے روایت کی۔ نسائی نے انہیں ثقہ کہا اور وہ بخاری کے بڑے شیوخ میں سے ہیں۔',[3,4])),
part('قراءت اور علمی مقام',
 P('محمد بن عاصم ثقفی نے کہا: میں نے ابو عبد الرحمن کو کہتے سنا: میں نوے سے سو کے درمیان ہوں؛ میں نے بصرہ میں چھتیس سال قرآن پڑھایا اور یہاں مکہ میں پینتیس سال۔',[5]),
 P('امام ذہبی نے کہا: انہوں نے نافع بن ابی نعیم سے حروف (قراءت) لیے اور میرا گمان ہے کہ ان پر تلاوت کی؛ ان کا ایک اپنا اختیار قراءت میں ہے جو ان کے بیٹے محمد نے ان سے روایت کیا۔ ان پر بہت سوں نے قراءت سیکھی۔',[6]),
 P('محمد بن مقرئ نے کہا: ابن مبارک سے جب میرے والد کے بارے میں پوچھا جاتا تو وہ کہتے: وہ خالص سونا تھے۔ ابو حاتم نے کہا: صدوق۔ خلیلی نے کہا: ثقات سے ان کی حدیث حجت ہے، اور وہ کچھ احادیث میں منفرد ہیں؛ اور ان کے بیٹے محمد ثقہ ہیں۔',[12,13,14])),
part('وفات',
 P('بخاری نے کہا: وہ مکہ میں 212 یا 213 ہجری میں فوت ہوئے۔ مطین نے کہا: 213 ہجری میں۔ امام ذہبی نے لکھا: وہ مشایخ الاسلام میں سے تھے رحمہ اللہ۔',[7,8,9])),
out=[{'replace':851,'ur':'مقرئ عبداللہ بن یزید اہوازی رحمہ اللہ','ar':'المقرئ عبد الله بن يزيد الأهوازي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/788_muqri_ahwazi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
