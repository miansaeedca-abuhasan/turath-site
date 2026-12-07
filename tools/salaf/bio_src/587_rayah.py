#!/usr/bin/env python3
"""Writes tools/salaf/bio/587_rayah.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1459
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
 P('شہرت: ریاح بن عمرو قیسی بصری رحمہ اللہ',[0]),
 P('کنیت: ابو مہاصر',[0]),
 P('درجہ: عابد، زاہد، بڑے مرتبے والے',[0]))
part('تعارف، اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: ریاح بن عمرو ابو مہاصر عبادت گزار، بصری، زاہد اور اللہ کی طرف متوجہ رہنے والے تھے، اور بڑے مرتبے والے تھے۔',[0]),
 P('انہوں نے مالک بن دینار، حسان بن ابی سنان اور ایک جماعت سے سنا۔',[1]),
 P('امام ذہبی نے لکھا: وہ حدیث میں کم، اور اللہ کے خوف اور مراقبے میں بہت زیادہ تھے۔',[2]),
 P('ان سے سیار بن حاتم، علی بن حسن بن ابی مریم اور دوسروں نے روایت کی۔',[3]),
 P('کہا گیا ہے کہ انہوں نے حسن بصری سے بھی روایت کی، اور یہ بات حلیۃ الاولیاء میں ہے۔',[10]))
part('ان کے اقوال',
 P('علی بن ابی مریم نے کہا: ریاح قیسی نے فرمایا: میرے چالیس سے کچھ اوپر گناہ ہیں، اور میں نے ہر گناہ کے لیے ایک لاکھ مرتبہ استغفار کیا ہے۔ ہم اس نقل کی سند پر حکم نہیں لکھتے۔',[4]),
 P('سیار نے کہا: ریاح بن عمرو نے ہمیں بیان کیا، میں نے مالک بن دینار کو فرماتے سنا: بندہ صدیقین کے مرتبے تک اس وقت تک نہیں پہنچتا جب تک اپنی بیوی کو بیوہ کی طرح نہ چھوڑ دے اور کتوں کے کوڑے کے ڈھیروں میں پناہ نہ لے۔ یہ مالک بن دینار کا قول ہے، ہم اس نقل کی سند پر حکم نہیں لکھتے۔',[9]))
out=[{'replace':637,'ur':'ریاح بن عمرو قیسی بصری رحمہ اللہ','ar':'رياح بن عمرو القيسي أبو المهاصر رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/587_rayah.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
