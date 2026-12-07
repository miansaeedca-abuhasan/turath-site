#!/usr/bin/env python3
"""Writes tools/salaf/bio/661_muhammad_harb.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1599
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
 P('شہرت: ابو عبد اللہ محمد بن حرب خولانی حمصی، ابرش رحمہ اللہ؛ محمد بن ولید زبیدی کے کاتب تھے۔',[0]),
 P('درجہ: امام، حافظ، فقیہ۔ ابن سعد نے ذکر کیا کہ وہ دمشق کے قاضی بنے۔',[0,3]))
part('اساتذہ اور شاگرد',
 P('انہوں نے محمد بن زیاد الہانی، بحیر بن سعد، عمر بن رؤبہ، محمد بن ولید زبیدی، صفوان بن عمرو، اوزاعی اور دوسروں سے روایت کی۔',[1]),
 P('ان سے ابو مسہر، محمد بن وہب بن عطیہ، اسحاق بن راہویہ، کثیر بن عبید، ابو التقی یزنی، محمد بن مصفیٰ، ابو عتبہ حجازی اور بہت سے لوگوں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین اور دوسروں نے انہیں ثقہ کہا، اور وہ شامیوں کی حدیث کو خوب مضبوطی سے روایت کرنے والے تھے۔ ابو حاتم نے کہا: صالح الحدیث۔ محمد بن عوف طائی نے کہا: ثقہ۔',[4,5,6]),
 P('کلاباذی نے لکھا کہ ان کی احادیث صحیح بخاری میں علم، طب اور صلاۃ الخوف کے ابواب میں ہیں۔ امام ذہبی کو ان کی ایک حدیث منافق کی صفت کے بارے میں عالی سند سے ملتی ہے۔',[7,11]))
part('وفات',
 P('یزید بن عبد ربہ نے کہا: وہ 194 ہجری میں فوت ہوئے۔',[8]))
out=[{'replace':717,'ur':'محمد بن حرب خولانی رحمہ اللہ','ar':'محمد بن حرب الخولاني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/661_muhammad_harb.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
