#!/usr/bin/env python3
"""Writes tools/salaf/bio/658_muhammad_salama.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1595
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
 P('شہرت: ابو عبد اللہ محمد بن سلمہ حرانی رحمہ اللہ',[0]),
 P('درجہ: امام، محدث، مفتی۔',[0]),
 P('ان کی روایت صحیح بخاری کے سوا (مسلم اور چاروں سنن) کتابوں میں موجود ہے۔',[5]))
part('اساتذہ اور شاگرد',
 P('انہوں نے خصیف جزری، محمد بن عجلان، محمد بن اسحاق، اپنے ماموں ابو عبد الرحیم خالد بن ابی یزید اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے ابو جعفر نفیلی، احمد بن حنبل، محمد بن صباح جرجرائی، حسن بن احمد بن ابی شعیب حرانی، عمرو بن ہشام ابو امیہ، ابو یوسف محمد بن احمد صیدلانی، محمد بن وہب بن ابی کریمہ اور کئی لوگوں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('ابن سعد نے کہا: ثقہ اور فاضل تھے۔',[3]))
part('وفات',
 P('ابن سعد کے مطابق وہ 191 ہجری کے آخر میں فوت ہوئے؛ ابو جعفر نفیلی نے کہا: 192 ہجری کے آغاز میں فوت ہوئے۔ دونوں اقوال ذکر کیے گئے ہیں، ہم ان میں سے کسی کو ترجیح نہیں دیتے۔',[3,4]))
out=[{'replace':714,'ur':'محمد بن سلمہ حرانی رحمہ اللہ','ar':'محمد بن سلمة الحراني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/658_muhammad_salama.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
