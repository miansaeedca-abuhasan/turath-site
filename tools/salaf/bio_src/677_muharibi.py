#!/usr/bin/env python3
"""Writes tools/salaf/bio/677_muharibi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1628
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
 P('شہرت: ابو محمد عبد الرحمن بن محمد بن زیاد محاربی کوفی رحمہ اللہ؛ حافظ، ثقہ۔ ان کی پیدائش ہشام بن عبد الملک کے دور میں ہوئی۔',[0,1]),
 P('انہوں نے عبد الملک بن عمیر، لیث بن ابی سلیم، اسماعیل بن ابی خالد، اعمش، فضیل بن غزوان، عاصم احول، محمد بن عمرو بن علقمہ اور دوسروں سے روایت کی۔',[2]),
 P('ان سے احمد بن حنبل، ابو کریب، ہناد بن السری، ابو سعید الاشج، حسن بن عرفہ، علی بن حرب، ابن ابی شیبہ کے دونوں بیٹوں اور بہت سوں نے روایت کی۔',[3]))
part('ائمہ کے اقوال',
 P('وکیع نے کہا: وہ لمبی احادیث کے کتنے بڑے حافظ تھے! یحییٰ بن معین نے کہا: ثقہ۔ ابو حاتم نے کہا: صدوق۔',[4,5]),
 P('ابو نعیم نے کہا: ہم سفیان ثوری کے پاس ہوتے اور زہد کی کوئی حدیث آتی تو وہ کہتے: ابن المحاربی! یہ اپنے باب (فن) کی چیز لے لو۔',[7]),
 P('ابو داود نے کہا: ان کے بیٹے عبد الرحیم ان سے زیادہ حافظ ہیں۔',[6]))
part('کلام اور وضاحت',
 P('ابن معین نے کہا: ان کے پاس مجہول لوگوں سے منکر احادیث ہیں؛ ابو حاتم نے بھی کہا کہ وہ مجہولوں سے منکر احادیث روایت کرتے ہیں جس سے اپنی حدیث خراب کرتے ہیں۔',[8,9]),
 P('عبد اللہ بن احمد نے کہا کہ ہم تک پہنچا کہ وہ تدلیس کرتے تھے اور معمر سے ان کا سماع معلوم نہیں؛ امام احمد کا گمان ہے کہ انہوں نے ایک حدیث سیف بن محمد (جو کذاب تھا) سے سنی ہو۔ امام ذہبی نے کہا: اگر محاربی نے یہ حدیث بیان کی ہو تو اسناد قوی ہے مگر متن میں نکارت ہے۔',[10,11,12]))
part('وفات',
 P('امام ذہبی نے کہا: محاربی 195 ہجری میں فوت ہوئے۔',[13]))
out=[{'replace':734,'ur':'محاربی عبد الرحمن بن محمد رحمہ اللہ','ar':'المحاربي عبد الرحمن بن محمد رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/677_muharibi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
