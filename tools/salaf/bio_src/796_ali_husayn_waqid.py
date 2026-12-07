#!/usr/bin/env python3
"""Writes tools/salaf/bio/796_ali_husayn_waqid.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1854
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
 P('شہرت: ابو الحسن علی بن حسین بن واقد مروزی، خراسان کے فاتح امیر عبداللہ بن عامر بن کریز قرشی کے آزاد کردہ غلام کی نسل سے، امام، محدث اور صدوق رحمہ اللہ۔',[0]),
 P('وہ عالم اور اپنے والد کی طرح صاحب حدیث تھے۔ کہا جاتا ہے کہ ان کا خاندان اصلاً نیشاپور کا تھا، پھر مرو منتقل ہو گیا۔ ان کی ولادت 130 ہجری میں ہوئی۔',[3,2,5]),
 P('انہوں نے اپنے والد، ابو حمزہ سکری، سلیم مولیٰ شعبی، ہشام بن سعد مدنی، خارجہ بن مصعب، عبداللہ بن عمر عمری اور ان کے طبقے سے روایت کی۔ ان سے اسحاق بن راہویہ، محمود بن غیلان، علی بن خشرم، رجاء بن مرجی، محمد بن عقیل بن خویلد، محمد بن رافع، ابو الدرداء عبد العزیز بن منیب اور دوسروں نے روایت کی۔',[1,4])),
part('جرح و تعدیل',
 P('امام نسائی نے کہا: ان میں کوئی حرج نہیں۔ ابو حاتم نے کہا: حدیث میں ضعیف ہیں۔',[6,7]),
 P('امام ذہبی نے فرمایا: امام بخاری نے ان سے الادب المفرد میں روایت کی، امام مسلم نے اپنی کتاب کے مقدمے میں اور سنن والوں نے بھی، اور وہ حسن الحدیث اور بڑے مرتبے والے ہیں۔',[9])),
part('وفات',
 P('امام بخاری نے کہا: ان کی وفات 211 ہجری میں ہوئی۔',[8])),
out=[{'replace':859,'ur':'علی بن حسین بن واقد مروزی رحمہ اللہ','ar':'علي بن الحسين بن واقد المروزي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/796_ali_husayn_waqid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
