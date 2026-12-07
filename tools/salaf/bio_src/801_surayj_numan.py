#!/usr/bin/env python3
"""Writes tools/salaf/bio/801_surayj_numan.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1860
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
 P('شہرت: امام، ابو الحسین (اور کہا گیا: ابو الحسن) سریج بن نعمان بن مروان جوہری لؤلؤی بغدادی رحمہ اللہ۔ امام ذہبی نے لکھا: وہ بڑے محدثین میں سے تھے۔',[0,6]),
 P('انہوں نے فلیح بن سلیمان، حماد بن سلمہ، نافع بن عمر مکی، عبداللہ بن مؤمل مخزومی، حشرج بن نباتہ، ابو عوانہ، حماد بن زید اور ان کے طبقے سے روایت کی۔ ان سے امام بخاری، اور باقی ائمہ ستہ (امام مسلم کے سوا) ایک واسطے سے، نیز امام احمد بن حنبل، احمد بن منیع، محمد بن رافع، اسماعیل سموی، ابو بکر صاغانی، ابو زرعہ رازی، ابراہیم حربی اور بہت سوں نے روایت کی۔',[1,2,3])),
part('جرح و تعدیل',
 P('ابو داؤد نے ان کی توثیق کی اور کہا کہ انہوں نے بعض احادیث میں غلطی کی۔ امام نسائی اور دوسروں نے کہا: ان میں کوئی حرج نہیں۔',[4,5])),
part('وفات',
 P('حنبل نے کہا: ان کی وفات عید الاضحیٰ کے دن 217 ہجری میں ہوئی۔',[7])),
out=[{'replace':864,'ur':'سریج بن نعمان جوہری رحمہ اللہ','ar':'سريج بن النعمان الجوهري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/801_surayj_numan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
