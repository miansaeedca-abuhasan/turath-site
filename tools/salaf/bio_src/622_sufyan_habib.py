#!/usr/bin/env python3
"""Writes tools/salaf/bio/622_sufyan_habib.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1535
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
 P('شہرت: سفیان بن حبیب بصری بزاز رحمہ اللہ',[0]),
 P('کنیت: ابو محمد',[0]),
 P('درجہ: حافظ، ثبت',[0]),
 P('وفات: 183 ہجری (خلیفہ)؛ ایک اور قول: 186 ہجری',[6,7]))
part('اساتذہ اور شاگرد',
 P('انہوں نے عاصم احول، سلیمان تیمی، خالد حذاء، حجاج بن ابی عثمان اور دوسروں سے روایت کی۔',[1]),
 P('ان سے ابو حفص فلاس، حسن بن قزعہ، حمید بن مسعدہ، نصر بن علی اور دوسروں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('ابو یحییٰ صاعقہ نے علی بن المدینی کو کہتے سنا: ہمارے ساتھیوں میں سے جس نے حدیث طلب کی، اس کا اہتمام کیا، اسے حفظ کیا اور اس پر قائم رہا اور اس میں لگا رہا، ان میں سے تین کے سوا کوئی نہیں: یحییٰ بن سعید قطان، سفیان بن حبیب اور یزید بن زریع؛ انہوں نے حدیث کو نہیں چھوڑا اور حدیث بیان کرنے تک اس سے غافل نہیں ہوئے۔',[3,4]),
 P('ابو حاتم رازی نے کہا: سفیان بن حبیب ثقہ ہیں، اور سعید بن ابی عروبہ کی حدیث کو لوگوں میں سب سے زیادہ جاننے والے ہیں۔',[5]))
part('وفات',
 P('خلیفہ نے لکھا: وہ 183 ہجری میں فوت ہوئے، اور دوسرے نے کہا: 186 ہجری میں۔ ہم ان میں فیصلہ نہیں کرتے۔',[6,7]))
out=[{'replace':678,'ur':'سفیان بن حبیب بزاز رحمہ اللہ','ar':'سفيان بن حبيب البزاز رحمه الله (ت ١٨٣هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/622_sufyan_habib.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
