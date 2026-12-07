#!/usr/bin/env python3
"""Writes tools/salaf/bio/668_shuayb_ishaq.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1616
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
 P('شہرت: ابو شعیب شعیب بن اسحاق بن عبد الرحمن قرشی (ولاء کے رشتے سے)، دمشقی، حنفی رحمہ اللہ',[0]),
 P('درجہ: امام، فقیہ۔ انہوں نے امام ابو حنیفہ سے فقہ لی، اور اہل الرائے کے ثقہ، متقن اور حدیث کو خوب مضبوطی سے روایت کرنے والوں میں سے تھے۔',[0,1]),
 P('ان کا شمار بڑے فقہاء میں ہوتا ہے۔',[6]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ہشام بن عروہ، عبید اللہ بن عمر، ابن جریج، اوزاعی اور کئی دوسروں سے روایت کی۔',[2]),
 P('ان سے اسحاق، دحیم، ابن عائذ، داود بن رشید، عبد الوہاب جوبرانی اور دوسروں نے روایت کی؛ ان کے بیٹے شعیب بن شعیب ان سے روایت نہ لے سکے۔ ان سے ترمذی کے سوا کتب ستہ کے مصنفین نے روایت لی ہے۔',[3,4,7]))
part('وفات',
 P('وہ دمشق میں رجب 189 ہجری میں فوت ہوئے، اور ان کی عمر 72 برس تھی۔',[5]))
out=[{'replace':724,'ur':'شعیب بن اسحاق دمشقی رحمہ اللہ','ar':'شعيب بن إسحاق الدمشقي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/668_shuayb_ishaq.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
