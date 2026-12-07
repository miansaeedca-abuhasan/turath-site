#!/usr/bin/env python3
"""Writes tools/salaf/bio/634_dayghum.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1553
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
 P('شہرت: ابو بکر ضیغم بن مالک راسبی بصری رحمہ اللہ',[0]),
 P('درجہ: زاہد، قدوہ، ربانی',[0]),
 P('انہوں نے تابعین سے علم لیا۔',[1]),
 P('ان سے ابن مالک، سیار بن حاتم اور ان کے آزاد کردہ ابو ایوب نے روایت کی۔',[2]))
part('عبادت اور تقویٰ',
 P('عبد الرحمن بن مہدی نے کہا: میں نے صلاح و فضل میں ضیغم جیسا کوئی نہیں دیکھا۔',[3]),
 P('ابن الاعرابی نے کہا: دن رات میں ان کا وظیفہ چار سو رکعت تھا، وہ اتنا کھڑے ہوئے کہ کمر جھک گئی، اور وہ اللہ سے ڈرنے والے، بہت رونے والے تھے۔',[4]),
 P('علی بن المدینی نے کہا: ضیغم نے اپنی کتابیں دفن کر دیں، وہ رات کا ایک تہائی سوتے اور دو تہائی عبادت کرتے۔',[5]),
 P('ان کا قول ہے: عبادت کی جو حلاوت ان کے دلوں میں داخل ہوتی ہے اس کے ذریعے وہ کوشش پر قوت پاتے ہیں۔',[7]))
part('وفات',
 P('ضیغم 180 ہجری میں فوت ہوئے، اور اسی دن ان کے ساتھی بسر بن منصور عابد بھی فوت ہوئے۔',[6]))
out=[{'replace':690,'ur':'ضیغم بن مالک راسبی رحمہ اللہ','ar':'ضيغم بن مالك الراسبي رحمه الله (ت ١٨٠هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/634_dayghum.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
