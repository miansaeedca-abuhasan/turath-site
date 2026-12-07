#!/usr/bin/env python3
"""Writes tools/salaf/bio/743_ibn_abi_fudayk.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1761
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
 P('شہرت: ابو اسماعیل محمد بن اسماعیل بن مسلم بن ابی فدیک (ان کا نام دینار ہے) دیلی، ان کے موالی میں سے، مدنی رحمہ اللہ۔ امام، ثقہ، محدث۔',[0]),
 P('انہوں نے سلمہ بن وردان، ضحاک بن عثمان، ابن ابی ذئب، ابراہیم بن فضل مخزومی اور اہل مدینہ کی ایک جماعت سے روایت کی۔ انہوں نے حدیث کے لیے سفر نہیں کیا؛ وہ سچے، علم اور طلب والے تھے۔',[1,2]),
 P('ان سے ابراہیم بن منذر حزامی، سلمہ بن شبیب، احمد بن ازہر، عبد بن حمید، ابو عتبہ احمد بن فرج، محمد بن عبد اللہ بن عبد الحکم، ہارون حمال، حسین بن عیسیٰ بسطامی، محمد بن مصفیٰ اور بہت سے لوگوں نے روایت کی۔',[3]))
part('ائمہ کے اقوال اور وفات',
 P('ابو داود نے کہا: انہوں نے محمد بن عمرو بن علقمہ سے ایک ہی حدیث سنی۔ امام ذہبی نے کہا: یہ ان کے ملنے والے سب سے قدیم شیخ ہیں۔',[4,5]),
 P('امام بخاری نے کہا: وہ 200 ہجری میں فوت ہوئے۔ ابن سعد نے کہا: وہ 199 ہجری میں فوت ہوئے اور وہ حجت نہیں ہیں۔ امام ذہبی نے اس پر کہا کہ ابن سعد نے ایسا ہی کہا ہے۔',[6,7,8]),
 P('امام ذہبی نے فرمایا: ابن ابی فدیک سے ائمہ کی جماعت نے دلیل لی اور کئی اہل علم نے انہیں ثقہ کہا؛ لیکن معن ان سے زیادہ حافظ اور زیادہ پختہ تھے، اور ان کی عالی سندیں ہمیں کئی مقامات پر ملی ہیں۔',[9]))
out=[{'replace':802,'ur':'ابن ابی فدیک محمد بن اسماعیل دیلی رحمہ اللہ','ar':'ابن أبي فديك محمد بن إسماعيل الديلي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/743_ibn_abi_fudayk.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
