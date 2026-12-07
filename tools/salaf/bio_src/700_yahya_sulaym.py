#!/usr/bin/env python3
"""Writes tools/salaf/bio/700_yahya_sulaym.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1673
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
 P('شہرت: ابو زکریا یحییٰ بن سلیم قرشی طائفی، ادمی، حذاء، خزاز رحمہ اللہ؛ مکہ میں مقیم، عمر رسیدہ محدث۔',[0]),
 P('انہوں نے عبد اللہ بن عثمان بن خثیم، اسماعیل بن امیہ، عبید اللہ بن عمر، ابن جریج، موسیٰ بن عقبہ اور ایک جماعت سے روایت کی۔ ان سے شافعی، احمد، اسحاق، محمد بن یحییٰ، کثیر بن عبید، حسن بن عرفہ، حسن بن محمد زعفرانی اور دوسروں نے روایت کی۔ امام احمد کے پاس ان سے صرف ایک حدیث ہے۔',[1,2,3]))
part('ائمہ کے اقوال اور وفات',
 P('ابن سعد نے کہا: ثقہ، کثیر الحدیث۔ یحییٰ بن معین نے کہا: ثقہ۔',[4,8]),
 P('امام شافعی نے کہا: وہ فاضل آدمی تھے، ہم انہیں ابدال میں شمار کرتے تھے؛ جب گدھے یا کسی سواری پر سوار ہوتے تو اسے «چل» نہیں کہتے تھے، بلکہ «لا الہ الا اللہ» کہتے تھے۔',[5]),
 P('نسائی نے کہا: وہ قوی نہیں ہیں۔ امام احمد نے کہا: میں نے انہیں احادیث میں خلط کرتے دیکھا تو انہیں چھوڑ دیا۔ ہم ان اقوال میں کوئی فیصلہ نہیں کرتے۔',[6,7]),
 P('احمد بزی نے کہا: یحییٰ بن سلیم کی وفات 195 ہجری میں ہوئی۔',[9]))
out=[{'replace':757,'ur':'یحییٰ بن سلیم طائفی رحمہ اللہ','ar':'يحيى بن سليم الطائفي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/700_yahya_sulaym.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
