#!/usr/bin/env python3
"""Writes tools/salaf/bio/838_surini.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1914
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
 P('شہرت: امام، حافظ، ماہر، نیشاپور کے محدث، ابو اسحاق ابراہیم بن نصر سورینی رحمہ اللہ۔ وہ اسحاق (بن راہویہ) کے رفقاء میں سے تھے، امام ذہبی نے انہیں ان کی جلد وفات کی وجہ سے پہلے ذکر کیا۔',[0,2]),
 P('انہوں نے ابن مبارک، جریر بن عبد الحمید، ابو بکر بن عیاش اور ان کے طبقے سے سنا۔ ان سے ابو زرعہ، ابو حاتم، احمد بن یوسف اور دوسروں نے روایت کی۔ انہوں نے «المسند» تصنیف کی اور ابو زرعہ انہیں مقدم رکھتے اور ان کی عظمت بیان کرتے تھے۔',[1,3,4])),
part('وفات',
 P('وہ بابک خرمی کے خلاف جنگ میں شہید ہوئے، 213 ہجری میں، اور کہا گیا: 210 ہجری میں، ادھیڑ عمر میں۔ ہم نے ان میں سے کسی ایک کو اختیار نہیں کیا۔',[5])),
out=[{'replace':903,'ur':'سورینی ابو اسحاق ابراہیم بن نصر رحمہ اللہ','ar':'السوريني أبو إسحاق إبراهيم بن نصر رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/838_surini.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
