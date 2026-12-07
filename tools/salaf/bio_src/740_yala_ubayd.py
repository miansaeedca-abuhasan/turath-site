#!/usr/bin/env python3
"""Writes tools/salaf/bio/740_yala_ubayd.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1757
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
 P('شہرت: ابو یوسف یعلیٰ بن عبید بن ابی امیہ طنافسی کوفی، حافظ، ثقہ، امام رحمہ اللہ؛ چند بھائیوں (محدثین) میں سے ایک۔ کوفہ میں سند کا علو جعفر بن عون کے ساتھ ان پر ختم ہوا۔',[0,3]),
 P('انہوں نے یحییٰ بن سعید انصاری، اسماعیل بن ابی خالد، اعمش، عبد الملک بن ابی سلیمان، ابو حیان تیمی، زکریا بن ابی زائدہ، ابن اسحاق اور دوسروں سے روایت کی۔ ان سے اسحاق بن راہویہ، محمد بن عبد اللہ بن نمیر، محمود بن غیلان، ہارون حمال، علی بن حرب، عبد بن حمید، محمد بن یحییٰ ذہلی اور دوسروں نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال اور وفات',
 P('امام احمد بن حنبل نے کہا: وہ صحیح الحدیث اور ذاتی طور پر نیک تھے۔ یحییٰ بن معین نے کہا: ثقہ۔ ابو حاتم رازی نے کہا: وہ اپنے والد کی اولاد میں حدیث میں سب سے زیادہ پختہ ہیں۔',[4,5,7]),
 P('سعید بن ایوب بخاری نے کہا: یعلیٰ بن عبید اپنی اکثر احادیث یا جو کچھ ان کے پاس تھا وہ سب یاد رکھتے تھے، اور میں نے وکیع سے بڑا حافظ نہیں دیکھا۔',[6]),
 P('احمد بن عبد اللہ بن یونس نے کہا: میں نے یعلیٰ بن عبید سے افضل کوئی نہیں دیکھا اور نہ کسی کو دیکھا کہ وہ اپنے علم سے اللہ کی رضا چاہتا ہو سوائے یعلیٰ بن عبید کے۔ احمد بن فرات نے کہا: میں نے یعلیٰ کو کبھی ہنستے نہیں دیکھا۔',[8,9]),
 P('کہا گیا ہے کہ سفیان ثوری سے جو انہوں نے لیا اس میں وہ پختہ نہ تھے۔ ابن سعد نے کہا: وہ کوفہ میں 5 شوال 209 ہجری کو فوت ہوئے۔',[10,11]))

out=[{'replace':799,'ur':'یعلیٰ بن عبید طنافسی رحمہ اللہ','ar':'يعلى بن عبيد الطنافسي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/740_yala_ubayd.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
