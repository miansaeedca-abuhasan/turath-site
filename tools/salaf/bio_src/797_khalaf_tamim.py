#!/usr/bin/env python3
"""Writes tools/salaf/bio/797_khalaf_tamim.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1855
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
 P('شہرت: امام، زاہد، ابو عبد الرحمٰن خلف بن تمیم تمیمی کوفی، آل جعدہ کے آزاد کردہ غلام رحمہ اللہ۔ وہ جہاد کے لیے مصیصہ میں آ کر ٹھہرے اور ابراہیم بن ادہم کی صحبت اختیار کی۔',[0,1]),
 P('انہوں نے عاصم بن محمد، ابو بکر نہشلی، ثوری، زائدہ اور کئی دوسروں سے روایت کی۔ ان سے ابو اسحاق فزاری (جو ان کے شیوخ میں سے ہیں)، محمد بن سعد، احمد دورقی، صاعقہ، دوری، صاغانی، محمد بن فرج ازرق اور عباس ترقفی نے روایت کی۔ ان کے پاس سفیان ثوری سے دس ہزار احادیث تھیں۔',[2,3,8])),
part('جرح و تعدیل',
 P('ابو حاتم نے ان کی توثیق کی۔ یحییٰ بن معین نے کہا: صدوق ہیں۔ یعقوب بن شیبہ نے کہا: ثقہ ہیں، عبادت گزاروں اور مجاہدوں میں سے ہیں۔',[4,5,6])),
part('وفات',
 P('ابن سعد نے کہا: ان کی وفات 213 ہجری میں ہوئی۔',[7])),
out=[{'replace':860,'ur':'خلف بن تمیم تمیمی کوفی رحمہ اللہ','ar':'خلف بن تميم التميمي الكوفي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/797_khalaf_tamim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
