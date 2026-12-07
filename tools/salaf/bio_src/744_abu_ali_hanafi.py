#!/usr/bin/env python3
"""Writes tools/salaf/bio/744_abu_ali_hanafi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1762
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
 P('شہرت: ابو علی حنفی عبید اللہ بن عبد المجید رحمہ اللہ۔ امام، صدوق؛ ابو بکر حنفی کے بھائی۔ ان دونوں کے دو اور بھائی شریک اور عمیر تھے جو مشہور نہ ہوئے۔',[0]),
 P('انہوں نے ہشام دستوائی، قرہ بن خالد، اسماعیل بن مسلم، مالک بن مغول، ابن ابی ذئب، عکرمہ بن عمار، عبد الرحمٰن بن ابی الزناد اور بہت سے دوسرے لوگوں سے روایت کی۔',[1]),
 P('ان سے بندار، اسحاق کوسج، ابو محمد دارمی، محمد بن یحییٰ ذہلی، علی بن نصر جہضمی، ان کے والد، سلیمان بن سیف، محمد بن یونس کدیمی اور بہت سے دوسروں نے روایت کی۔ امام ذہبی نے کہا کہ ان کی حدیث ہمیں غیلانیات اور قطیعیات میں عالی سند کے ساتھ ملتی ہے۔',[2,3]))
part('ائمہ کے اقوال اور وفات',
 P('ابو حاتم رازی اور دوسرے ائمہ نے کہا: ان میں کوئی حرج نہیں۔',[4]),
 P('کدیمی نے کہا: وہ 209 ہجری میں فوت ہوئے۔',[5]))
out=[{'replace':803,'ur':'ابو علی حنفی عبیداللہ بن عبدالمجید رحمہ اللہ','ar':'أبو علي الحنفي عبيد الله بن عبد المجيد رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/744_abu_ali_hanafi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
