#!/usr/bin/env python3
"""Writes tools/salaf/bio/595_yunus_habib.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1469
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
 P('شہرت: یونس بن حبیب ضبی بصری رحمہ اللہ (ضبہ کے آزاد کردہ غلام)',[0,1]),
 P('کنیت: ابو عبد الرحمن',[1]),
 P('درجہ: نحو کے امام',[0]),
 P('وفات: 183 ہجری، عمر 83 سال',[4,5]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو عمرو بن علاء اور حماد بن سلمہ سے سیکھا۔',[2]),
 P('ان سے کسائی، سیبویہ، فراء اور دوسروں نے سیکھا۔',[3]),
 P('ان کا ایک حلقہ تھا جس میں طلبہ، ادیب اور فصیح عرب آتے تھے۔ انہوں نے عبد اللہ بن ابی اسحاق سے ملاقات کی اور ایک لفظ کے بارے میں ان سے پوچھا۔',[6]),
 P('ان کی قرآن اور لغات پر تصانیف ہیں۔ کہا گیا ہے کہ انہوں نے نہ شادی کی اور نہ کنیز رکھی۔',[8,9]))
part('وفات',
 P('خلیفہ بن خیاط نے ان کی وفات 183 ہجری میں لکھی، اور ان کی عمر تراسی سال تھی۔',[4,5]),
 P('ثعلب نے ان کا ذکر کیا تو کہا: وہ سو سال سے تجاوز کر گئے تھے۔ یہ دونوں اقوال مختلف ہیں، ہم ان میں فیصلہ نہیں کرتے۔',[7]))
out=[{'replace':645,'ur':'یونس بن حبیب ضبی نحوی بصری رحمہ اللہ','ar':'يونس بن حبيب الضبي النحوي رحمه الله (ت ١٨٣هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/595_yunus_habib.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
