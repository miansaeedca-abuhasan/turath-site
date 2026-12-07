#!/usr/bin/env python3
"""Writes tools/salaf/bio/827_nafi_saigh.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1900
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
 P('شہرت: مدینہ کے بڑے فقہاء میں سے، ابو محمد عبداللہ بن نافع صائغ مخزومی (بنو مخزوم کے موالی میں سے)، امام مالک کے شاگرد رحمہ اللہ۔ ان کی ولادت تقریباً 120 اور کچھ ہجری میں ہوئی۔ ان کی حدیث صحیح بخاری کے سوا کتب ستہ میں نقل ہوئی ہے۔',[0,7,8]),
 P('انہوں نے محمد بن عبداللہ بن حسن، اسامہ بن زید لیثی، مالک بن انس، ابن ابی ذئب، سلیمان بن یزید کعبی اور دوسروں سے روایت کی۔ ان سے محمد بن عبداللہ بن نمیر، احمد بن صالح، سحنون بن سعید، سلمہ بن شبیب، حسن بن علی خلال، یونس بن عبد الاعلیٰ اور دوسروں نے روایت کی۔ وہ حدیث میں بہت وسعت والے نہ تھے بلکہ فقہ میں ماہر تھے۔',[9,10,11])),
part('جرح و تعدیل',
 P('امام احمد سے ابو طالب نے نقل کیا: وہ امام مالک کی رائے والے تھے، اہل مدینہ کو فتویٰ دیتے تھے، صاحب حدیث نہ تھے اور حدیث میں تنگ تھے۔ یحییٰ بن معین نے کہا: ثقہ ہیں۔ امام بخاری نے کہا: ان کی کچھ باتیں پہچانی جاتی ہیں اور کچھ نہیں۔ ابو حاتم نے کہا: حفظ میں نرم ہیں اور ان کی کتاب زیادہ صحیح ہے۔ نسائی نے کہا: ان میں کوئی حرج نہیں۔ ابن عدی نے کہا: انہوں نے مالک سے غریب احادیث روایت کیں۔',[12,13,14,15,16,17]),
 P('ابن سعد نے کہا: انہوں نے امام مالک کا بہت سختی سے ساتھ لازم رکھا، پھر کہا: وہ معن سے کم درجے کے ہیں۔',[18,19])),
part('وفات',
 P('ابن سعد نے کہا: ان کی وفات رمضان 206 ہجری میں ہوئی۔ امام ذہبی نے کہا: ان کی وفات کے بارے میں یہی درست ہے اور اس کے سوا وہم اور تصحیف ہے۔ ابن عدی کی ان کے ترجمے میں جو غلطی ہوئی اس کی تفصیل امام ذہبی نے الگ ذکر کی ہے، ہم نے اسے یہاں نہیں لیا۔',[20,21,22])),
out=[{'replace':892,'ur':'عبد اللہ بن نافع صائغ رحمہ اللہ','ar':'عبد الله بن نافع الصائغ رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/827_nafi_saigh.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
