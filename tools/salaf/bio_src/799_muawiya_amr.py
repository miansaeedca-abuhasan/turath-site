#!/usr/bin/env python3
"""Writes tools/salaf/bio/799_muawiya_amr.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1857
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
 P('شہرت: امام، حافظ، صادق، ابو عمرو معاویہ بن عمرو بن مہلب ازدی معنی بغدادی رحمہ اللہ۔ انہیں ابن کرمانی بھی کہا جاتا تھا۔ وہ بغداد میں آ کر ٹھہرے اور وہاں کے لوگوں نے ان سے سماع کیا۔',[0,5,7]),
 P('انہوں نے اسرائیل، جریر بن حازم، زائدہ بن قدامہ، عبد الرحمٰن مسعودی، فضیل بن مرزوق اور ان کے طبقے سے روایت کی۔ ان سے امام بخاری نے (دوسرے لوگوں کے ساتھ ایک واسطے سے)، ابو بکر ابن ابی شیبہ، یحییٰ بن معین، ابو خیثمہ، عمرو بن ناقد، احمد بن منیع، ہارون حمال، عبد بن حمید، اور ان کے نواسے محمد بن احمد بن نضر ازدی اور دوسروں نے روایت کی۔',[1,2]),
 P('محمد بن سعد نے کہا: وہ زائدہ سے ان کی مصنف روایت کرتے ہیں اور ابو اسحاق فزاری سے کتاب السیرۃ فی دار الحرب روایت کرتے ہیں۔',[6])),
part('جرح و تعدیل اور اوصاف',
 P('امام احمد بن حنبل نے کہا: صدوق اور ثقہ ہیں۔ ابن معین نے کہا: وہ بہادر آدمی تھے، بیس آدمیوں سے مقابلے کی پروا نہ کرتے تھے۔',[3,4]),
 P('ان کے نواسے علی بن احمد بن نضر ازدی نے کہا: میں نے اپنے نانا معاویہ بن عمرو رحمہ اللہ کو دیکھا، وہ میری والدہ کے سرہانے تھے اور وہ نزع میں تھیں، تو انہوں نے ان کا چہرہ اور پاؤں قبلے کی طرف کر دیے، جب وفات کے قریب ہوئیں تو ہم سے پردہ کر دیا، اور ان کی نماز جنازہ پڑھائی اور چار تکبیریں کہیں۔ (اس کی سند پر ہمارا کوئی حکم نہیں)',[8])),
part('ولادت و وفات',
 P('ان کی ولادت 128 ہجری میں ہوئی اور وفات 214 ہجری میں۔ ابن سعد نے کہا: ان کی وفات اسی سال جمادی الاولیٰ کے شروع میں ہوئی۔',[9,10])),
out=[{'replace':862,'ur':'معاویہ بن عمرو ازدی رحمہ اللہ','ar':'معاوية بن عمرو الأزدي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/799_muawiya_amr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
