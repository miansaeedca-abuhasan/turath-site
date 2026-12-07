#!/usr/bin/env python3
"""Writes tools/salaf/bio/749_yahya_durays.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1770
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
 P('شہرت: ابو زکریا یحییٰ بن ضریس بن یسار بجلی (ان کے موالی میں سے)، رازی، قاضیِ رے رحمہ اللہ۔ قاضی، امام، حافظ۔ انہوں نے محمد بن ابی لیلیٰ کو دیکھا۔ وہ علم کے سمندروں میں سے تھے۔',[0,1,3]),
 P('انہوں نے ابن جریج، ابن اسحاق، زکریا بن اسحاق، فضیل بن مرزوق، ابراہیم بن طہمان، عمرو بن ابی قیس رازی، سفیان ثوری، زائدہ بن قدامہ اور ان کے طبقے کے لوگوں سے روایت کی۔',[2]),
 P('ان سے ابراہیم بن موسیٰ قزاز، ابو غسان زنیج، یحییٰ بن معین، ابن راہویہ، اسحاق بن فیض، یحییٰ بن اکثم، محمد بن حمید، موسیٰ بن نصر اور بہت سے لوگوں نے روایت کی؛ اور ان کے اساتذہ میں سے جریر بن عبد الحمید نے بھی ان سے روایت کی، جو ان کے حافظے سے متاثر تھے۔',[4,5]))
part('ائمہ کے اقوال اور وفات',
 P('نسائی نے کہا: ان میں کوئی حرج نہیں۔ یحییٰ بن معین نے کہا: یحییٰ بن ضریس ثقہ ہیں۔ ابراہیم بن موسیٰ حافظ نے کہا: میں نے حدیث ان سے سیکھی۔',[6,11,7]),
 P('علی بن مدینی اور ابو حاتم نے کہا: ان کے پاس حماد بن سلمہ سے دس ہزار حدیثیں تھیں۔ وکیع نے کہا: وہ لوگوں کے حافظوں میں سے ہیں، اگرچہ دو حدیثوں میں انہیں اختلاط ہوا۔',[8,12,13]),
 P('بخاری نے یوسف بن موسیٰ سے روایت کیا کہ یحییٰ بن ضریس ربیع الاول 203 ہجری میں فوت ہوئے۔ امام ذہبی نے کہا: وہ رے کے محدث محمد بن ایوب بجلی، مؤلف «فضائل القرآن»، کے دادا ہیں۔',[9,10]))
out=[{'replace':808,'ur':'یحییٰ بن ضریس، قاضیِ رَے رحمہ اللہ','ar':'يحيى بن الضريس قاضي الري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/749_yahya_durays.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
