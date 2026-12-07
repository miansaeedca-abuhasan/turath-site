#!/usr/bin/env python3
"""Writes tools/salaf/bio/708_damra.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1688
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
 P('شہرت: ابو عبد اللہ ضمرہ بن ربیعہ رملی رحمہ اللہ؛ امام، حافظ، قدوہ، فلسطین کے محدث۔ وہ محدث علی بن ابی حملہ کے مولیٰ تھے جو آل عتبہ بن ربیعہ قرشی کے مولیٰ تھے؛ کہا گیا کہ کسی اور کے مولیٰ تھے۔ ضمرہ اصل میں دمشقی تھے۔',[0,1,2]),
 P('انہوں نے ابراہیم بن ابی عبلہ، ادریس بن یزید اودی، یحییٰ بن ابی عمرو سیبانی، سفیان ثوری، اپنے مولیٰ علی بن ابی حملہ، عثمان بن عطاء خراسانی، خلید بن دعلج، عبد اللہ بن شوذب اور بہت سوں سے روایت کی۔',[3]),
 P('ان سے اسماعیل بن عیاش (جو ان کے شیخ ہیں)، نعیم بن حماد، ہشام بن عمار، صفوان بن صالح، ایوب بن محمد وزان، عمرو بن عثمان حمصی، حیوہ بن شریح، عبد اللہ بن ذکوان، عبدہ بن موہب، ابراہیم بن حمزہ اور بہت سوں نے روایت کی۔',[4]))
part('ائمہ کے اقوال اور وفات',
 P('امام احمد نے کہا: ضمرہ نیک آدمی، صالح الحدیث، ثقہ اور مامون لوگوں میں سے ہیں؛ شام میں ان جیسا کوئی نہ تھا، وہ ہمیں بقیہ سے زیادہ پسند ہیں؛ بقیہ کو پروا نہیں ہوتی تھی کہ وہ کس سے روایت کر رہے ہیں۔',[5]),
 P('ابن معین اور نسائی نے کہا: ثقہ۔ ابو حاتم نے کہا: صالح۔ آدم بن ابی ایاس نے کہا: میں نے اپنے سر سے نکلنے والی بات (یعنی فہم کے ساتھ بیان) کے معاملے میں ضمرہ سے زیادہ عقل مند کسی کو نہیں دیکھا۔',[6,7,8]),
 P('ابن سعد نے کہا: وہ ثقہ، مامون اور خیر والے تھے، وہاں ان سے افضل کوئی نہ تھا۔ ابن یونس نے کہا: وہ اپنے زمانے میں ان لوگوں کے فقیہ تھے۔',[9,11]),
 P('ابن سعد اور ابن یونس دونوں نے کہا: ان کی وفات رمضان 202 ہجری میں ہوئی۔',[10,11]))
out=[{'replace':765,'ur':'ضمرہ بن ربیعہ رملی رحمہ اللہ','ar':'ضمرة بن ربيعة الرملي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/708_damra.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
