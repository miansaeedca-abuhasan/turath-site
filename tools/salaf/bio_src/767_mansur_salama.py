#!/usr/bin/env python3
"""Writes tools/salaf/bio/767_mansur_salama.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1799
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
 P('شہرت: ابو سلمہ منصور بن سلمہ بن عبد العزیز بن صالح خزاعی، بغدادی رحمہ اللہ۔ حافظ، ناقد، حجت۔ ان کی پیدائش 140 ہجری کے بعد ہوئی۔ وہ اس فن کے ائمہ میں سے اور رجال اور علل کی بصیرت رکھنے والے تھے۔',[0,1,5]),
 P('انہوں نے عبد العزیز بن ابی سلمہ، حماد بن سلمہ، مالک بن انس، لیث بن سعد، یعقوب قمی، شریک قاضی، سلیمان بن بلال، ہشیم اور ان کے طبقے سے روایت کی۔ ان سے احمد بن حنبل، محمد بن عبد الرحیم صاعقہ، ابو بکر صاغانی، عباس دوری، ابو امیہ طرسوسی، احمد بن ابی خیثمہ اور بہت سے لوگوں نے روایت کی۔',[2,3]))
part('ائمہ کے اقوال اور وفات',
 P('یحییٰ بن معین اور دوسروں نے انہیں ثقہ کہا۔ احمد بن ابی خیثمہ نے کہا: میرے والد نے ابو سلمہ خزاعی کے پاس سے لوٹتے ہوئے مجھ سے کہا: آج تم نے ایک سینگ مارنے والے مینڈھے (یعنی بہت زور آور عالم) سے لکھا ہے۔ دارقطنی نے کہا: وہ ان بلند مرتبہ حفاظ میں سے ہیں جن سے رجال کے بارے میں پوچھا جاتا اور ان کی بات لی جاتی تھی؛ احمد بن حنبل اور ابن معین وغیرہ نے ان سے یہ علم لیا۔',[4,6,7]),
 P('ابن سعد نے کہا: وہ ثقہ تھے، حدیث بیان کرنے سے بچتے تھے، پھر کچھ دن حدیث بیان کی، پھر سرحد کی طرف نکلے اور مصیصہ میں 210 ہجری میں فوت ہوئے؛ ابو بکر اعین اور مطین نے بھی اسی سال بتایا، اور مطین نے ایک بار 209 ہجری بھی کہا، امام ذہبی نے کہا کہ پہلی بات صحیح ہے۔',[8,9,10,11]))
out=[{'replace':829,'ur':'منصور بن سلمہ خزاعی رحمہ اللہ','ar':'منصور بن سلمة الخزاعي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/767_mansur_salama.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
