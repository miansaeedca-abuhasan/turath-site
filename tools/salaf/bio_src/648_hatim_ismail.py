#!/usr/bin/env python3
"""Writes tools/salaf/bio/648_hatim_ismail.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1578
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
 P('شہرت: ابو اسماعیل حاتم بن اسماعیل کوفی پھر مدنی رحمہ اللہ، بنو عبد المدان کے آزاد کردہ',[0]),
 P('درجہ: محدث، حافظ',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ہشام بن عروہ، یزید بن ابی عبید، جعفر صادق، خثیم بن عراک، جعید بن عبد الرحمن، معاویہ بن ابی مزرد اور عمران قصیر سے روایت کی۔',[1]),
 P('ان سے قعنبی، قتیبہ، اسحاق، ہناد، ابو بکر بن ابی شیبہ، ابو کریب اور بہت سے لوگوں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل نے کہا: وہ مجھے دراوردی سے زیادہ محبوب ہیں۔ ایک جماعت نے انہیں ثقہ کہا۔',[3,4]))
part('وفات',
 P('ابن حبان نے کہا: وہ 9 جمادی الاولیٰ 187 ہجری کو فوت ہوئے۔',[5]))
out=[{'replace':704,'ur':'حاتم بن اسماعیل رحمہ اللہ','ar':'حاتم بن إسماعيل رحمه الله (ت ١٨٧هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/648_hatim_ismail.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
