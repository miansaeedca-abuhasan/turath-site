#!/usr/bin/env python3
"""Writes tools/salaf/bio/806_talq_ghannam.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1867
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
 P('شہرت: محدث، حافظ، طلق بن غنام بن طلق بن معاویہ نخعی کوفی، قاضی حفص بن غیاث نخعی کے چچازاد اور قضاء میں ان کے نائب رحمہ اللہ، اور قاضی شریک کے کاتب بھی تھے۔',[0]),
 P('انہوں نے زائدہ، شیبان، مسعودی، مالک بن مغول (جو ان کے سب سے بڑے شیخ تھے)، ہمام بن یحییٰ، شریک بن عبداللہ اور ایک جماعت سے سماع کیا۔ ان سے امام بخاری، اور سنن والوں نے ایک واسطے سے، امام احمد بن حنبل، ابو بکر اور عثمان (ابنا ابی شیبہ)، ابو کریب، ابو امیہ طرسوسی، عباس دوری، عبداللہ بن حسین مصیصی اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل اور وفات',
 P('ابن سعد نے کہا: ثقہ اور صدوق ہیں، اور ان کی وفات رجب 211 ہجری میں ہوئی۔ ابو داؤد نے کہا: صالح الحدیث ہیں۔',[3,4])),
out=[{'replace':869,'ur':'طلق بن غنام نخعی رحمہ اللہ','ar':'طلق بن غنام النخعي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/806_talq_ghannam.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
