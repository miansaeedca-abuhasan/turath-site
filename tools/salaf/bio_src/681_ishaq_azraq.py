#!/usr/bin/env python3
"""Writes tools/salaf/bio/681_ishaq_azraq.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1633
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
 P('شہرت: ابو محمد اسحاق بن یوسف بن مرداس قرشی واسطی، «ازرق» رحمہ اللہ؛ امام، حافظ، حجت۔ ان کی ولادت 117 ہجری میں ہوئی۔',[0,1]),
 P('انہوں نے اعمش، ابن عون، فضیل بن غزوان، مسعر بن کدام، سفیان، شریک اور کئی دوسروں سے حدیث روایت کی۔ وہ بڑے قراء میں سے تھے، انہوں نے حمزہ زیات پر قراءت پڑھی، ابو بکر بن عیاش سے حروف لیے اور ان کی ایک معروف اختیار (قراءت) ہے۔',[2,3,4,5]),
 P('ان سے احمد بن حنبل، یحییٰ بن معین، احمد بن منیع، محمد بن المثنیٰ، سعدان بن نصر، ابو جعفر بن المنادی اور دوسروں نے روایت کی؛ قراءت ان سے اسماعیل بن ہود واسطی اور عبد اللہ بن ہانی وغیرہ نے لی۔',[6,8]))
part('ائمہ کے اقوال',
 P('امام ذہبی نے کہا: وہ ائمہ حدیث میں سے تھے، حجت (بالاتفاق) تھے اور تقویٰ میں ان کا پختہ مقام تھا۔',[7,9]),
 P('کہا گیا کہ وہ بیس سال تک آسمان کی طرف سر نہیں اٹھاتے تھے (خشوع کی وجہ سے)، اور وہ شریک کے بارے میں لوگوں میں سب سے زیادہ علم رکھتے تھے؛ انہوں نے شریک سے چھ ہزار احادیث روایت کیں۔ یہ باتیں سند کے حکم کے بغیر نقل ہوئی ہیں۔',[10,12]))
part('وفات',
 P('کہا گیا ہے کہ وہ 195 ہجری میں فوت ہوئے۔',[11]))
out=[{'replace':738,'ur':'اسحاق ازرق واسطی رحمہ اللہ','ar':'إسحاق الأزرق الواسطي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/681_ishaq_azraq.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
