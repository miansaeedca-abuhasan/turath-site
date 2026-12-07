#!/usr/bin/env python3
"""Writes tools/salaf/bio/830_ibn_raja_makki.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1904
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
 P('شہرت: امام، ابو عمران بصری، پھر مکی، عالم، صاحب حدیث، وکیع کے ہم عصروں میں سے رحمہ اللہ۔ ان کی روایت مسلم، ابو داؤد، نسائی اور ابن ماجہ نے نقل کی ہے۔',[0]),
 P('انہوں نے عبداللہ بن عثمان بن خثیم، عبید اللہ بن عمر، اسماعیل بن امیہ، ایوب سختیانی، موسیٰ بن عقبہ، ہشام بن حسان، ابن جریج اور دوسروں سے روایت کی، اور نیچے اتر کر شریک اور مالک سے بھی۔ ان سے احمد بن حنبل، سریج بن یونس، ابن معین، قواریری، محمد بن یحییٰ عدنی، ہشام بن عمار، صدقہ بن فضل اور دوسروں نے روایت کی۔',[1,2,3])),
part('جرح و تعدیل',
 P('اثرم نے کہا: میں نے امام احمد کو ان کا ذکر کرتے سنا تو انہوں نے ان کے معاملے کو اچھا کہا۔ میمونی نے امام احمد سے نقل کیا: میں نے انہیں 187 ہجری میں دیکھا۔ یحییٰ بن معین نے کہا: ثقہ ہیں۔ ابو حاتم نے کہا: صدوق ہیں۔ نسائی نے کہا: عبداللہ بن رجاء دو ہیں، مکی اور بصری، اور دونوں میں کوئی حرج نہیں۔ ابن سعد نے کہا: ثقہ، کثیر الحدیث، بصری تھے، مکہ میں رہے اور وہیں فوت ہوئے۔',[4,5,6,7,8,9])),
part('وفات',
 P('امام ذہبی نے کہا: وہ 190 ہجری کے بعد فوت ہوئے، میرا گمان یہی ہے۔ ان کی وفات کا صحیح سال ہمارے پاس ذکر نہیں۔',[10])),
out=[{'replace':895,'ur':'عبد اللہ بن رجاء مکی رحمہ اللہ','ar':'عبد الله بن رجاء المكي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/830_ibn_raja_makki.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
