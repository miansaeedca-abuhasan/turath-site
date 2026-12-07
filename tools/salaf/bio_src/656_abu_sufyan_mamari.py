#!/usr/bin/env python3
"""Writes tools/salaf/bio/656_abu_sufyan_mamari.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1592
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
 P('شہرت: ابو سفیان محمد بن حمید بصری معمری رحمہ اللہ',[0]),
 P('درجہ: حافظ، حجت۔ وہ معمر بن راشد کے پاس یمن کی طرف سفر کرنے کی وجہ سے «معمری» مشہور ہوئے۔',[0,1]),
 P('وہ نیک، عبادت گزار، پختہ اور متقی لوگوں میں سے تھے۔',[2]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ہشام بن حسان، معمر، سفیان ثوری اور دوسروں سے روایت کی۔',[3]),
 P('ان سے سریج بن یونس، ابو خیثمہ، نفیلی، ابن نمیر، عمرو ناقد، ابو سعید اشج، حمید بن ربیع، سفیان بن وکیع اور دوسروں نے روایت کی۔',[4]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین اور ابو داود نے انہیں ثقہ قرار دیا۔',[5]),
 P('خطیب بغدادی نے کہا: وہ صلاح اور عبادت کے ساتھ مذکور ہیں۔',[7]),
 P('یحییٰ بن معین نے کہا: عبد الرزاق مجھے ان سے زیادہ پسند ہیں۔',[8]),
 P('امام ذہبی نے لکھا کہ امام بخاری نے ان سے روایت نہیں لی، اور ابو سفیان حمیری واسطی سے روایت لی ہے جن کے بارے میں کچھ کلام ہے۔',[6]))
part('وفات',
 P('ابن قانع نے کہا: معمری 182 ہجری میں فوت ہوئے۔',[9]))
out=[{'replace':712,'ur':'ابو سفیان معمری رحمہ اللہ','ar':'أبو سفيان المعمري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/656_abu_sufyan_mamari.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
