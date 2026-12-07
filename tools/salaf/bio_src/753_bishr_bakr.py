#!/usr/bin/env python3
"""Writes tools/salaf/bio/753_bishr_bakr.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1775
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
 P('شہرت: ابو عبد اللہ بشر بن بکر بجلی، دمشقی پھر تنیسی رحمہ اللہ۔ امام، حجت۔ ان کی پیدائش 124 ہجری میں ہوئی؛ محمد بن وزیر نے انہیں یہ کہتے سنا۔',[0,1]),
 P('انہوں نے اوزاعی، عبدہ بنت خالد بن معدان، ابو بکر بن ابی مریم حمصی، عبد الرحمٰن بن یزید بن جابر، سعید بن عبد العزیز اور ایک جماعت سے روایت کی۔',[2]),
 P('ان سے ان کے بیٹے احمد، ابن وہب (جو ان سے بڑے تھے)، شافعی، حمیدی، دحیم، ابو الطاہر بن سرح، حارث بن اسد ہمدانی (محاسبی نہیں)، ربیع مرادی، ابن عبد الحکم اور بحر بن نصر نے روایت کی۔',[3]))
part('ائمہ کے اقوال اور وفات',
 P('ابو زرعہ نے کہا: ثقہ۔ دارقطنی نے بھی انہیں اسی طرح ثقہ قرار دیا۔',[4,5]),
 P('ابن یونس نے کہا: ان کا زیادہ تر قیام تنیس اور دمیاط میں رہا اور دمیاط میں وہ ذوالقعدہ 205 ہجری میں فوت ہوئے۔',[6]),
 P('خطیب نے کہا: ان سے روایت کرنے والوں میں آخری سلیمان بن شعیب کیسانی ہیں جو 280 ہجری تک زندہ رہے۔',[7]))
out=[{'replace':812,'ur':'بشر بن بکر تنیسی رحمہ اللہ','ar':'بشر بن بكر التنيسي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/753_bishr_bakr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
