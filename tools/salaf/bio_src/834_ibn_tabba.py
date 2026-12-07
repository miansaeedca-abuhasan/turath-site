#!/usr/bin/env python3
"""Writes tools/salaf/bio/834_ibn_tabba.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1909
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
 P('شہرت: حافظ کبیر، ثقہ، ابو جعفر محمد بن عیسیٰ بن نجیح، ابن طباع بغدادی رحمہ اللہ۔ وہ شام منتقل ہوئے اور ثغور کے علاقے میں اذنہ میں مرابط رہے۔ انہیں مشایخ اسلام میں شمار کیا گیا۔',[0,1,4]),
 P('انہوں نے مالک، حماد بن زید، ابو عوانہ، جویریہ بن اسماء، قزعہ بن سوید، شریک بن عبداللہ اور دوسروں سے روایت کی۔ ان سے ابو داؤد نے روایت کی، امام بخاری نے ان کی روایت تعلیقاً ذکر کی، نیز محمد بن یحییٰ ذہلی، عبداللہ دارمی، ابراہیم بن یعقوب جوزجانی اور دوسروں نے روایت کی۔',[2,3])),
part('جرح و تعدیل',
 P('امام احمد نے ان کا ذکر کیا تو کہا: سمجھ دار اور ہوشیار ہیں، اور کہا: ابو جعفر ہوشیار، فہم والے ہیں۔ علی بن مدینی نے کہا: میں نے یحییٰ بن سعید اور عبد الرحمٰن کو ان سے ہشیم کی حدیث کے بارے میں پوچھتے دیکھا، اور میں ہشیم کی حدیث کا ان سے بڑھ کر عالم کسی کو نہیں جانتا۔ ابو حاتم نے کہا: محمد بن طباع ثقہ، مامون ہیں، میں نے محدثین میں ابواب کا ان سے زیادہ حافظ نہیں دیکھا۔ اپنے والد (ابو حاتم) سے ابن ابی حاتم نے نقل کیا: محمد مجھے زیادہ پسند ہیں، اسحاق بلند مرتبہ تھے اور محمد زیادہ متقن۔',[5,7,8,9,10,13,14]),
 P('ابو داؤد نے کہا: محمد فقہ حاصل کرتے تھے، چالیس ہزار کے قریب احادیث انہیں یاد تھیں اور کبھی کبھی تدلیس بھی کرتے تھے۔ نسائی وغیرہ نے کہا: ثقہ ہیں۔ ابن حبان نے کہا: وہ ہشیم کے بارے میں ان سب سے زیادہ جاننے والے تھے۔',[16,17,18])),
part('وفات',
 P('ان کی وفات ثغور میں 224 ہجری میں ہوئی۔',[19])),
out=[{'replace':899,'ur':'ابن طباع محمد بن عیسیٰ رحمہ اللہ','ar':'ابن الطباع محمد بن عيسى رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/834_ibn_tabba.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
