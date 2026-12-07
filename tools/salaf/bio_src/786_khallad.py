#!/usr/bin/env python3
"""Writes tools/salaf/bio/786_khallad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1832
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
 P('شہرت: امام، محدث، صدوق، ابو محمد سلمی، کوفی رحمہ اللہ۔ انہوں نے عیسیٰ بن طہمان (جو انس رضی اللہ عنہ کے شاگرد تھے)، فطر بن خلیفہ، عبد الواحد بن ایمن، سفیان ثوری اور بہت سوں سے سنا، اور حدیث کا اہتمام کیا۔',[0,1]),
 P('ان سے بخاری، ابو زرعہ، ان کے چچا اسماعیل بن یزید، بشر بن موسیٰ، محمد بن یونس کدیمی اور دوسروں نے روایت کی۔ ابو داود اور ترمذی نے ایک شخص کے واسطے سے ان سے روایت کی، اور ابو حاتم اور حنبل بن اسحاق نے بھی ان سے لیا۔',[2,3,4])),
part('علماء کے اقوال اور وفات',
 P('ابو داود نے کہا: ان میں کوئی حرج نہیں۔ محمد بن عبد اللہ بن نمیر نے کہا: صدوق ہیں، مگر ان کی حدیث میں تھوڑی غلطی ہے۔',[5,6]),
 P('بخاری نے کہا: انہوں نے مکہ میں سکونت رکھی اور وہیں 213 ہجری کے قریب فوت ہوئے۔ حنبل نے کہا: 217 ہجری میں فوت ہوئے۔ (ہم نے ان میں سے کسی کو ترجیح نہیں دی۔)',[7,8])),
out=[{'replace':849,'ur':'خلاد بن یحییٰ سلمی رحمہ اللہ','ar':'خلاد بن يحيى السلمي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/786_khallad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
