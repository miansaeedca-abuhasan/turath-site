#!/usr/bin/env python3
"""Writes tools/salaf/bio/748_yahya_bukayr.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1769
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
 P('شہرت: ابو زکریا یحییٰ بن ابی بکیر بن نسر بن اسید عبدی، قیسی (ان کے موالی میں سے)، کوفی، قاضیِ کرمان رحمہ اللہ۔ حافظ، حجت، فقیہ۔ ان کے والد کا نام نسر بتایا گیا ہے اور بشر اور بشیر بھی کہا گیا ہے۔',[0,1,2,3]),
 P('انہوں نے بغداد وغیرہ میں شعبہ، زائدہ، ابراہیم بن طہمان، ابو جعفر رازی، اسرائیل، زہیر اور دوسروں سے حدیث بیان کی۔',[4]),
 P('ان سے احمد بن سعید دارمی، عیسیٰ بن ابی حرب، عباس دوری، محمد بن سعد عوفی، حارث بن ابی اسامہ، علی بن سہل، ابراہیم بن حارث بغدادی، ان کے پوتے عبد اللہ بن محمد بن یحییٰ بن ابی بکیر اور ایک جماعت نے روایت کی۔',[5]))
part('ائمہ کے اقوال اور وفات',
 P('یحییٰ بن معین اور احمد عجلی نے انہیں ثقہ قرار دیا۔',[6]),
 P('محمد بن مثنیٰ نے کہا: وہ 208 ہجری میں فوت ہوئے، اور ابن قانع نے کہا: 209 ہجری میں۔',[7,8]))
out=[{'replace':807,'ur':'یحییٰ بن ابی بکیر، قاضیِ کرمان رحمہ اللہ','ar':'يحيى بن أبي بكير قاضي كرمان رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/748_yahya_bukayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
