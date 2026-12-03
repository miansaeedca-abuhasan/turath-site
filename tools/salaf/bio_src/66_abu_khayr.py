#!/usr/bin/env python3
"""Writes tools/salaf/bio/66_abu_khayr.json (Siyar row 747)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=747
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
S='517';T='36–38'
part('شخصیت کا خلاصہ',
 P('شہرت: ابو الخیر مرثد بن عبداللہ یزنی، مصری',[0]),
 P('لقب و مقام: امام؛ دیار مصر کے عالم اور مفتی',[0]),
 P('نسبت: یَزَن، جو قبیلہ حمیر کی ایک شاخ ہے',[1]),
 P('درجہ: تابعی؛ سیدنا عقبہ بن عامر رضی اللہ عنہ کے خاص شاگرد',[2,3]),
 P('وفات: 90 ہجری',[6]))
part('تعارف',
 P('امام ذہبی نے لکھا: ابو الخیر یزنی مصری، امام، دیار مصر کے عالم اور ان کے مفتی تھے۔',[0]),
 P('امام ذہبی نے وضاحت کی: یزن حمیر کی ایک شاخ ہے۔',[1]),
 PS('ابن سعد نے لکھا: ابو الخیر کا نام مرثد بن عبداللہ یزنی ہے، حمیر سے؛ وہ ثقہ تھے، فضل اور عبادت والے تھے۔',9,S))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے سیدنا ابو ایوب انصاری، سیدنا زید بن ثابت، سیدنا ابو بصرہ غفاری، سیدنا عقبہ بن عامر، سیدنا عمرو بن عاص اور ان کے بیٹے سیدنا عبداللہ بن عمرو رضی اللہ عنہم اور ایک جماعت سے روایت کی۔',[2]),
 P('امام ذہبی نے لکھا: وہ ایک مدت تک سیدنا عقبہ رضی اللہ عنہ کے ساتھ رہے اور ان سے فقہ حاصل کی۔',[3]),
 P('امام ذہبی نے لکھا: ان سے جعفر بن ربیعہ، عبد الرحمن بن شماسہ، یزید بن ابی حبیب، عبید اللہ بن ابی جعفر، عیاش بن عباس قتبانی اور ایک جماعت نے روایت کی۔',[4]))
part('فتویٰ اور علمی مقام',
 P('ابو سعید بن یونس نے کہا: وہ اپنے زمانے میں اہل مصر کے مفتی تھے، اور مصر کے والی عبد العزیز بن مروان انہیں فتویٰ کے لیے اپنی مجلس میں حاضر کیا کرتے تھے۔',[5]))
part('وفات',
 P('ابن عون نے کہا: ابو الخیر 90 ہجری میں فوت ہوئے۔',[6]),
 PS('ابن سعد نے لکھا: وہ 90 ہجری میں ولید بن عبد الملک کی خلافت میں فوت ہوئے۔',9,S),
 PT('امام ذہبی نے «تاریخ الاسلام» میں 90 ہجری میں فوت ہونے والوں کے ذیل میں خالد بن یزید بن معاویہ اور عبد الرحمن بن مسور زہری کے ساتھ ان کا نام لکھا۔',6,T))
out=[{'replace':117,'ur':'ابو الخیر مرثد بن عبداللہ یزنی رحمہ اللہ','ar':'أبو الخير مرثد بن عبد الله اليزني رحمه الله (ت ٩٠هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/66_abu_khayr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
