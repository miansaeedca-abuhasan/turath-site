#!/usr/bin/env python3
"""Writes tools/salaf/bio/822_husayn_hafs.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1894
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
 P('شہرت: امام، ثقہ، جلیل، یکتا فقیہ، ابو محمد حسین بن حفص بن فضل بن یحییٰ بن ذکوان ہمدانی اصبہانی، اصل کوفی رحمہ اللہ۔ انہوں نے بہت سا علم نقل کیا، فقہ پڑھی، اور اہل کوفہ کے مذہب پر فتویٰ دیا، اور اصبہان کی ریاست، قضاء اور فتاویٰ کا معاملہ ان کے پاس تھا۔',[0,1]),
 P('انہوں نے سفیان ثوری، اسرائیل، ابراہیم بن طہمان، عبد العزیز بن ابی رواد، سفیان بن عیینہ، ہشام بن سعد، قاضی ابو یوسف اور دوسروں سے روایت کی۔ ان سے ان کے پوتے احمد بن محمد بن حسین، اسماعیل سموی، اسید بن عاصم، عمر بن شبہ، احمد بن فرات، ابو قلابہ رقاشی، محمد بن اسماعیل صائغ، یحییٰ بن حاتم عسکری، کدیمی اور بہت سوں نے روایت کی۔ ان سے روایت کرنے والوں میں آخری محمد بن ابراہیم جیرانی ہیں۔',[2,3,7])),
part('جرح و تعدیل اور وفات',
 P('ابو حاتم نے کہا: ان کا مقام صدق ہے، اور وہ مجھے عصام بن یزید جبّر سے زیادہ محبوب ہیں۔ ان کی وفات 212 ہجری میں ہوئی اور وہ اسی (80) کی دہائی میں تھے۔',[4,8])),
out=[{'replace':887,'ur':'حسین بن حفص اصبہانی رحمہ اللہ','ar':'الحسين بن حفص الأصبهاني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/822_husayn_hafs.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
