#!/usr/bin/env python3
"""Writes tools/salaf/bio/719_yahya_salam.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1709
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
 P('شہرت: ابو زکریا یحییٰ بن سلام بن ابی ثعلبہ بصری، امام، علامہ، افریقیہ (مغرب) میں قیام پذیر رحمہ اللہ۔ ان کی پیدائش 124 ہجری میں ہوئی۔',[0,8]),
 P('انہوں نے سعید بن ابی عروبہ، فطر بن خلیفہ، شعبہ، مسعودی، ثوری اور مالک سے روایت کی، اور حسن بصری کے شاگردوں سے قراءات لیں، جمع و تصنیف کی۔ ان سے ابن وہب (جو ان کے ہم طبقہ ہیں)، ان کے بیٹے محمد بن یحییٰ، احمد بن موسیٰ، محمد بن عبد اللہ بن عبد الحکم، بحر بن نصر اور دوسروں نے روایت کی۔',[1,2,3]),
 P('ابو عمرو دانی نے کہا: انہوں نے حروف (قراءات) حسن بصری کے شاگردوں اور دوسروں سے روایت کیں، آثار کی راہ سے ان کی قراءت میں ایک اختیار ہے، وہ مدت تک افریقیہ میں رہے اور لوگوں نے ان سے ان کی تفسیر سنی جس کی مثل متقدمین میں کسی کے پاس نہیں، اور ان کی کتاب «الجامع» بھی۔',[6,7]))
part('ائمہ کے اقوال اور وفات',
 P('ابو حاتم نے کہا: صدوق۔ ابن عدی نے کہا: ان کی حدیث ضعف کے باوجود لکھی جاتی ہے۔ دانی نے ان کے بارے میں کہا: ثقہ، پختہ، کتاب و سنت کے عالم، اور لغت و عربیت کی معرفت رکھنے والے۔',[4,5,8]),
 P('ابن یونس نے کہا: وہ حج کے بعد مصر میں صفر 200 ہجری میں فوت ہوئے۔',[9]))
out=[{'replace':778,'ur':'یحییٰ بن سلام بصری رحمہ اللہ','ar':'يحيى بن سلّام البصري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/719_yahya_salam.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
