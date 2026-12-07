#!/usr/bin/env python3
"""Writes tools/salaf/bio/618_abd_salam_harb.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1527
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
 P('شہرت: عبد السلام بن حرب ملائی نہدی بصری، پھر کوفی رحمہ اللہ، ابو نعیم (ملائی) کے شریک',[0]),
 P('درجہ: صاحب حدیث و حفظ، ثقہ، حافظ',[1,5]),
 P('پیدائش: 91 ہجری (ایک قول)',[12]),
 P('وفات: 187 ہجری',[12]))
part('اساتذہ اور شاگرد',
 P('وہ لمبی عمر پانے والے تھے۔ انہوں نے ایوب سختیانی، عطاء بن سائب، اسحاق بن عبد اللہ بن ابی فروہ، خالد حذاء اور ایک جماعت سے روایت کی۔',[1,2]),
 P('ان سے ابو بکر بن ابی شیبہ، ہناد بن سری، ابو سعید اشج، حسن بن عرفہ اور دوسروں نے روایت کی، اور ان کے شیوخ میں سے محمد بن اسحاق اور قیس بن ربیع نے بھی ان سے روایت کی۔',[3,4]))
part('ائمہ کے اقوال',
 P('ترمذی نے کہا: ثقہ، حافظ ہیں۔ یحییٰ بن معین نے کہا: ثقہ ہیں، اور کوفی انہیں ثقہ کہتے ہیں۔ یعقوب بن شیبہ نے کہا: ثقہ ہیں، ان کی حدیث میں نرمی ہے، اور وہ حدیث بیان کرنے میں سخت تھے۔',[5,6,8]),
 P('قواریری نے کہا: میں ان کے پاس آیا اور کہا: مجھے حدیث بیان کیجئے، میں بصرہ سے آیا ہوا مسافر ہوں۔ تو انہوں نے کہا: گویا تم کہتے ہو کہ میں آسمان سے آیا ہوں! اور انہوں نے مجھے حدیث بیان نہ کی۔',[9,10,11]))
part('وفات',
 P('کہا گیا ہے کہ وہ انس رضی اللہ عنہ کی زندگی میں 91 ہجری میں پیدا ہوئے اور 187 ہجری میں فوت ہوئے۔ امام ذہبی نے کہا: شاید انہوں نے طلب علم کا آغاز اس وقت کیا جب وہ پختہ عمر کو پہنچ چکے تھے۔',[12,13]))
out=[{'replace':674,'ur':'عبد السلام بن حرب ملائی رحمہ اللہ','ar':'عبد السلام بن حرب الملائي رحمه الله (ت ١٨٧هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/618_abd_salam_harb.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
