#!/usr/bin/env python3
"""Writes tools/salaf/bio/828_nafi_zubayri.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1901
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
 P('شہرت: ثابت بن عبداللہ بن زبیر بن عوام قرشی اسدی مدنی کے پوتے، عبداللہ بن نافع زبیری، جو «صغیر» کے نام سے معروف ہیں رحمہ اللہ۔',[0]),
 P('انہوں نے اپنے بھائی عبداللہ بن نافع کبیر، مالک اور عبد العزیز بن ابی حازم سے روایت کی۔ ان سے محمد بن یحییٰ ذہلی، ہارون حمال، یعقوب بن شیبہ، عباس دوری، احمد بن معذل فقیہ، ابو عتبہ حمصی اور دوسروں نے روایت کی۔ ان کی روایت نسائی اور ابن ماجہ نے نقل کی ہے۔',[1,2,3,9])),
part('جرح و تعدیل اور صفات',
 P('یحییٰ بن معین نے کہا: صدوق ہیں۔ امام بخاری نے کہا: ان کی احادیث معروف ہیں۔ ان کے چچا زاد زبیر (بن بکار) نے کہا: وہ مدینہ میں قریش کی نظروں کا مرکز تھے، اپنی وضع قطع، فقہ اور پاک دامنی میں، اور بہت روزے رکھتے تھے۔',[4,5,6])),
part('وفات',
 P('زبیر نے کہا: ان کی وفات محرم 216 ہجری میں ہوئی اور ان کی عمر ستر سال تھی۔ امام بخاری نے بھی ان کی وفات اسی طرح ذکر کی، اور یہ عبداللہ صائغ کی وفات کے دس سال بعد ہے۔',[7,8])),
out=[{'replace':893,'ur':'عبد اللہ بن نافع زبیری رحمہ اللہ','ar':'عبد الله بن نافع الزبيري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/828_nafi_zubayri.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
