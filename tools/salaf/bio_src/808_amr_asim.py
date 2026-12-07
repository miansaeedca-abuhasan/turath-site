#!/usr/bin/env python3
"""Writes tools/salaf/bio/808_amr_asim.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1871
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
 P('شہرت: حافظ، ثقہ راویوں میں سے، عمرو بن عاصم کلابی قیسی بصری رحمہ اللہ۔ انہوں نے اپنے دادا عبید اللہ بن وازع، شعبہ، جریر بن حازم، ہمام بن یحییٰ اور ان کے طبقے سے سماع کیا۔ ان سے امام بخاری، ابو محمد دارمی، عبد بن حمید، یعقوب فسوی، کدیمی اور بہت سوں نے روایت کی۔',[0,1,2]),
 P('امام ذہبی نے لکھا: وہ امام بخاری کے بڑے شیوخ میں شمار ہوتے ہیں۔',[7])),
part('جرح و تعدیل اور وفات',
 P('یحییٰ بن معین نے ان کی توثیق کی، اور امام نسائی نے کہا: ان میں کوئی حرج نہیں۔ اسحاق بن سیار نے کہا: میں نے انہیں کہتے سنا کہ میں نے حماد بن سلمہ سے تیرہ ہزار سے کچھ زیادہ احادیث لکھیں۔ امام بخاری نے کہا: ان کی وفات 213 ہجری میں ہوئی۔',[3,4,5,6])),
out=[{'replace':871,'ur':'عمرو بن عاصم کلابی رحمہ اللہ','ar':'عمرو بن عاصم الكلابي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/808_amr_asim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
