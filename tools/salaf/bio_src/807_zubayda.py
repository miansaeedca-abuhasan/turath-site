#!/usr/bin/env python3
"""Writes tools/salaf/bio/807_zubayda.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1868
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
 P('شہرت: زبیدہ ام جعفر بنت جعفر بن منصور عباسیہ، خلیفہ امین محمد بن ہارون رشید کی والدہ رحمہا اللہ۔ کہا گیا ہے کہ ان کے سوا کسی عباسی خاتون نے خلیفہ کو جنم نہیں دیا۔ ان کے دادا منصور نے انہیں زبیدہ کا لقب دیا۔',[0,1,2]),
 P('وہ بڑی شان و مال والی تھیں، حج کے راستے میں ان کے قابل تعریف آثار ہیں۔ ان کی شان کا ایک نشان یہ ہے کہ جب انہوں نے حج کیا تو ان پر پچپن ملین سے کچھ زیادہ درہم خرچ ہوئے۔ ان کے محل میں تقریباً سو کنیزیں تھیں جو سب قرآن حفظ کرتی تھیں۔',[2,3,4]),
 P('مامون ان کی بہت تعظیم کرتا تھا۔ انہوں نے ایک بار اس سے کہا: اگر میں نے ایک خلیفہ بیٹا کھو دیا تو مجھے ایک خلیفہ بیٹا عوض میں ملا جسے میں نے جنم نہیں دیا، اور جس نے آپ جیسا عوض پایا وہ خسارے میں نہیں۔',[5,6])),
part('وفات',
 P('ان کی وفات 216 ہجری میں ہوئی۔',[7])),
out=[{'replace':870,'ur':'زبیدہ ام جعفر رحمہا اللہ','ar':'زبيدة أم جعفر رحمها الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/807_zubayda.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
