#!/usr/bin/env python3
"""Writes tools/salaf/bio/738_abu_amir_aqadi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1754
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
 P('شہرت: ابو عامر عبد الملک بن عمرو قیسی عقدی بصری، امام، حافظ، بصرہ کے محدث رحمہ اللہ۔ وہ بنو قیس کے «عقدیین» کے آزاد کردہ غلام تھے اور خضاب نہیں لگاتے تھے۔',[0,5]),
 P('انہوں نے زکریا بن اسحاق، ایمن بن نابل، افلح بن حمید، قرہ بن خالد، محمد بن ابی حمید، عمر بن ابی زائدہ، عکرمہ بن عمار اور دوسروں سے روایت کی۔ ان سے امام احمد، ابن راہویہ، ابو خیثمہ، اسحاق کوسج، احمد بن فرات، عباس دوری، محمد بن شداد مسمعی، محمد بن یحییٰ ذہلی اور دوسروں نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال اور وفات',
 P('امام ذہبی نے کہا: وہ مشایخِ اسلام اور ثقہ ناقلین میں سے تھے۔ نسائی نے کہا: ثقہ، مامون۔ دوسروں نے کہا: وہ اہل بصرہ کے حفاظ میں سے تھے۔',[3,4,6]),
 P('محمد بن سعد اور نصر جہضمی نے کہا: وہ 204 ہجری میں فوت ہوئے۔',[8]))
out=[{'replace':797,'ur':'ابو عامر عقدی رحمہ اللہ','ar':'أبو عامر العقدي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/738_abu_amir_aqadi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
