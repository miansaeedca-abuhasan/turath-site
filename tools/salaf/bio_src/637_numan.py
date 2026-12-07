#!/usr/bin/env python3
"""Writes tools/salaf/bio/637_numan.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1558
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
 P('شہرت: ابو المنذر نعمان بن عبد السلام بن حبیب تیمی (تیم اللہ بن ثعلبہ) اصبہانی رحمہ اللہ',[0]),
 P('درجہ: امام، اصبہان کے مفتی، فقیہ، زاہد؛ ان کی کچھ تصانیف تھیں۔',[0,1]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن جریج، ابو حنیفہ، مسعر، سفیان ثوری، شعبہ بن الحجاج اور دوسروں سے روایت کی۔',[2]),
 P('ان سے ان کے بیٹے محمد، عبد الرحمن بن مہدی، عفان، سلیمان شاذکونی، محمد بن المنہال، عامر بن ابراہیم، صالح بن مہران، محمد بن المغیرہ اور دوسروں نے روایت کی۔',[3]))
part('زہد اور وفات',
 P('ابو نعیم حافظ نے کہا: وہ عبادت گزار زاہدوں میں سے تھے؛ انہوں نے حکمرانوں سے میل جول کی وجہ سے اپنی جاگیریں چھوڑ دیں، ان کا مسلک سفیان ثوری کا تھا اور انہوں نے ابو حنیفہ کی مجلس اختیار کی۔',[4]),
 P('ابو نعیم کے مطابق وہ 183 ہجری میں فوت ہوئے۔',[4]))
out=[{'replace':693,'ur':'نعمان بن عبد السلام تیمی رحمہ اللہ','ar':'النعمان بن عبد السلام التيمي رحمه الله (ت ١٨٣هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/637_numan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
