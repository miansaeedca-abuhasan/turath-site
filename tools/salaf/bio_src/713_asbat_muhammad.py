#!/usr/bin/env python3
"""Writes tools/salaf/bio/713_asbat_muhammad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1697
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
 P('شہرت: ابو محمد اسباط بن محمد بن ابی نصر قرشی کوفی رحمہ اللہ؛ شیخ، امام، محدث۔',[0]),
 P('انہوں نے ابو اسحاق شیبانی، زکریا بن ابی زائدہ، اعمش، عمرو بن قیس ملائی اور کئی دوسروں سے روایت کی۔ ان سے امام احمد، اسحاق بن راہویہ، حسن بن محمد زعفرانی، ابو شیبہ کے بیٹے، ابو کریب، محمد بن عبید، ان کے بیٹے عبید بن اسباط اور حسن بن علی بن عفان نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال اور وفات',
 P('ابن معین نے کہا: ثقہ۔ محمد بن عبد اللہ بن عمار نے کہا: وکیع نے ہم سے کہا: اسباط بن محمد کے پاس تین ہزار احادیث ہیں، ان سے سنو۔',[3,4]),
 P('حسن بن عیسیٰ نے کہا: میں نے ابن مبارک سے ان کے اور ابن فضیل کے بارے میں پوچھا تو وہ خاموش رہے، پھر کہا: میں نہیں سمجھتا کہ ہمارے ساتھی ان دونوں سے راضی ہیں۔ (یہ جرح مبہم ہے، سیر میں اس کی وجہ مذکور نہیں؛ ہم اس پر کوئی حکم نہیں لگاتے۔)',[5]),
 P('ان کی وفات محرم 200 ہجری میں ہوئی۔',[6]))
out=[{'replace':770,'ur':'اسباط بن محمد قرشی رحمہ اللہ','ar':'أسباط بن محمد القرشي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/713_asbat_muhammad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
