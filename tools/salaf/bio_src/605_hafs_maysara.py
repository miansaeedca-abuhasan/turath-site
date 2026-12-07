#!/usr/bin/env python3
"""Writes tools/salaf/bio/605_hafs_maysara.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1484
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
 P('شہرت: حفص بن میسرہ صنعانی عقیلی رحمہ اللہ، عسقلان میں مقیم',[0]),
 P('کنیت: ابو عمر',[0]),
 P('درجہ: محدث، امام، ثقہ',[0]),
 P('وفات: 181 ہجری (فسوی کے مطابق)',[7]))
part('اساتذہ اور شاگرد',
 P('انہوں نے زید بن اسلم، موسیٰ بن عقبہ، علاء بن عبد الرحمن، ہشام بن عروہ اور مقاتل بن حیان سے روایت کی۔',[1]),
 P('ان سے ثوری نے، جو ان سے بڑے ہیں، اور ابن وہب، آدم، سعید بن منصور، محمد بن ابی سری، ہیثم بن خارجہ اور سوید بن سعید نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('ابن معین اور احمد نے انہیں ثقہ کہا۔ ابو زرعہ نے کہا: ان میں کوئی حرج نہیں۔ ابو حاتم نے کہا: ان کا مقام سچائی ہے۔',[3,4,5]),
 P('کہا گیا ہے کہ وہ عبادت گزار اور ربانی تھے۔',[6]))
part('وفات',
 P('فسوی نے کہا: ان کی وفات 181 ہجری میں ہوئی۔',[7]))
out=[{'replace':655,'ur':'حفص بن میسرہ صنعانی رحمہ اللہ','ar':'حفص بن ميسرة الصنعاني رحمه الله (ت ١٨١هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/605_hafs_maysara.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
