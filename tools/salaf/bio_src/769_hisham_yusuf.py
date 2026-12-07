#!/usr/bin/env python3
"""Writes tools/salaf/bio/769_hisham_yusuf.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1802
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
 P('شہرت: ابو عبد الرحمٰن ہشام بن یوسف صنعانی رحمہ اللہ، امام، ثبت، یمن کے شہر صنعاء کے قاضی اور فقیہ۔ امام ذہبی کے بقول وہ عبد الرزاق کے ہم عصروں میں سے ہیں لیکن ان سے زیادہ جلیل اور پختہ ہیں، اور جلد وفات پانے کے باوجود ان کا ذکر معن بن عیسیٰ اور عبد الرحمٰن بن مہدی کے ساتھ کیا جاتا ہے۔',[0]),
 P('انہوں نے ابن جریج، معمر، سفیان ثوری، قاسم بن فیاض اور ایک جماعت سے روایت کی؛ وہ زیادہ روایت کرنے والے نہ تھے لیکن اچھی طرح ضبط کرنے والے تھے۔ ان سے ابراہیم بن موسیٰ فراء، یحییٰ بن معین، اسحاق بن راہویہ، عبد اللہ بن محمد مسندی اور بہت سے لوگوں نے روایت کی؛ احمد بن حنبل نے ان کو نہیں پایا۔',[1,2,3,4]))
part('ائمہ کے اقوال اور وفات',
 P('ابو حاتم نے کہا: ثقہ، متقن۔ ابو زرعہ رازی نے کہا: ہشام یمنیوں میں کتاب کے اعتبار سے سب سے زیادہ صحیح ہیں۔ عبد الرزاق نے کہا: اگر قاضی تمہیں حدیث بیان کریں تو تمہیں ان کے سوا کسی اور سے لکھنے کی ضرورت نہیں۔',[5,12,13]),
 P('ابراہیم بن یوسف نے ہشام کو کہتے سنا: سفیان ثوری یمن آئے تو کہا: تیز لکھنے والا کاتب تلاش کرو؛ انہوں نے مجھے چنا اور میں لکھتا رہا۔',[10,11]),
 P('امام ذہبی نے کہا: ہشام کی وفات 197 ہجری میں ہوئی، میرے گمان میں ستر کے عشرے میں۔',[14]))
out=[{'replace':832,'ur':'ہشام بن یوسف صنعانی رحمہ اللہ','ar':'هشام بن يوسف الصنعاني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/769_hisham_yusuf.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
