#!/usr/bin/env python3
"""Writes tools/salaf/bio/794_jawzajani.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1847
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
 P('شہرت: علامہ، امام، ابو سلیمان موسیٰ بن سلیمان جوزجانی حنفی، قاضی ابو یوسف اور امام محمد کے شاگرد رحمہ اللہ۔ انہوں نے ان دونوں سے اور ابن مبارک سے روایت کی۔ ان سے قاضی احمد بن محمد برتی، بشر بن موسیٰ، ابو حاتم رازی اور دوسروں نے روایت کی۔ ان کی تصانیف ہیں۔',[0,1,2,6]),
 P('امام ذہبی نے لکھا: وہ صدوق تھے اور اہل حدیث کے ہاں محبوب تھے۔ ابن حاتم نے کہا: وہ قرآن کو مخلوق کہنے والوں کی تکفیر کرتے تھے۔',[3,4]),
 P('کہا جاتا ہے کہ مامون نے ان کے سامنے قضاء کا عہدہ رکھا تو انہوں نے انکار کر دیا اور کہا کہ وہ اس کے اہل نہیں، تو مامون نے انہیں معاف کر دیا، اور اس انکار کی وجہ سے وہ لوگوں کی نظر میں بلند ہو گئے۔',[5])),
out=[{'replace':857,'ur':'جوزجانی موسیٰ بن سلیمان حنفی رحمہ اللہ','ar':'الجوزجاني موسى بن سليمان الحنفي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/794_jawzajani.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
