#!/usr/bin/env python3
"""Writes tools/salaf/bio/752_yahya_ishaq_sylhini.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1774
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
 P('شہرت: ابو زکریا یحییٰ بن اسحاق سیلحینی رحمہ اللہ (سالحین عراق کی بستیوں میں سے ہے)۔ حافظ، امام، ثبت۔ ان کی پیدائش 140 ہجری کے لگ بھگ ہوئی۔',[0,1,2]),
 P('انہوں نے یحییٰ بن ایوب مصری، موسیٰ بن علی بن رباح، ابان بن یزید، حماد بن سلمہ، سعید بن عبد العزیز دمشقی، یزید بن حیان (مقاتل کے بھائی)، محمد بن سلیمان اصبہانی، فلیح بن سلیمان، عبد العزیز بن ماجشون، ربیع بن بدر، لیث بن سعد، جعفر بن کیسان اور دوسروں سے روایت کی۔',[3]),
 P('ان سے احمد، ابن ابی شیبہ کے دو بیٹے، ہارون حمال، محمد بن سعد، محمد بن عبد اللہ مخرمی، احمد بن سیار مروزی، حارث بن ابی اسامہ، بشر بن موسیٰ، احمد بن ابی خیثمہ، احمد بن ملاعب، عباس دوری اور بہت سے لوگوں نے روایت کی۔',[4]))
part('ائمہ کے اقوال اور وفات',
 P('احمد بن حنبل نے کہا: صالح شیخ، ثقہ؛ انہوں نے شامیوں اور ابن لہیعہ سے سنا۔ یحییٰ بن معین نے عثمان دارمی کے سوال پر کہا: صدوق ہے، بیچارہ۔ ابن سعد نے کہا: وہ ثقہ اور اپنی حدیث کے حافظ تھے۔',[5,11,6]),
 P('ابن مدینی نے کہا: عبد الرحمٰن (بن مہدی) مبارک کی قبر میں گرہیں کھولنے والی حسن سے روایت پر انکار کرتے تھے، یعنی سیلحینی کی روایت پر۔ امام ذہبی نے ان کی ایک غریب روایت (دل کے دونوں کانوں کے کھانے کی ممانعت) ذکر کی اور بتایا کہ مسدد اور اسحاق بن اسرائیل نے اس کے خلاف اسے ایک انصاری سے مرسل روایت کیا ہے، اور ابو داود نے اسے مراسیل میں اسی طرح روایت کیا۔',[12,8,9,10]),
 P('امام ذہبی نے کہا: وہ حجت اور صدوق ہیں ان شاء اللہ؛ ان کی حدیث کی روایت حسن کے درجے سے نیچے نہیں آتی، اور وہ علم کے برتنوں میں سے تھے۔',[13]),
 P('ابن سعد نے کہا: وہ بغداد میں 210 ہجری میں فوت ہوئے، اور دوسروں نے اضافہ کیا کہ شعبان میں۔',[6,7]))
out=[{'replace':811,'ur':'یحییٰ بن اسحاق سیلحینی رحمہ اللہ','ar':'يحيى بن إسحاق السيلحيني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/752_yahya_ishaq_sylhini.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
