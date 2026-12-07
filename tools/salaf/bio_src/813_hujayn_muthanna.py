#!/usr/bin/env python3
"""Writes tools/salaf/bio/813_hujayn_muthanna.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1882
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
 P('شہرت: امام، ثقہ، ابو عمر حجین بن مثنیٰ یمانی لؤلؤی، بغداد میں مقیم رحمہ اللہ۔ ان کی اصل یمامہ سے تھی اور وہ خراسان کے قاضی رہے۔ وہ موتی اور جواہر کے تاجر تھے اور بازار سے وابستہ رہے۔',[0,4,5]),
 P('انہوں نے عبد العزیز بن ماجشون، عبد الرحمٰن بن ثابت بن ثوبان، مالک بن انس، لیث بن سعد اور دوسروں سے روایت کی۔ ان سے امام احمد بن حنبل، محمد بن رافع، حجاج بن شاعر، رمادی، عباس دوری، احمد بن منصور زاج اور دوسروں نے روایت کی۔ ابن سعد نے ان کی توثیق کی۔',[1,2,3])),
part('وفات',
 P('امام ذہبی نے لکھا: وہ تقریباً 210 ہجری تک باقی رہے اور ستر کی دہائی کی عمر میں تھے۔ (انہوں نے بھی وفات کا قطعی سال ذکر نہیں کیا)',[6])),
out=[{'replace':876,'ur':'حجین بن مثنیٰ یمانی رحمہ اللہ','ar':'حجين بن المثنى اليماني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/813_hujayn_muthanna.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
