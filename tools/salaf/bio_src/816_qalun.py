#!/usr/bin/env python3
"""Writes tools/salaf/bio/816_qalun.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1883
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
 P('شہرت: مدینہ کے مقرئ اور امام نافع کے شاگرد، امام، مجوّد، نحوی، ابو موسیٰ عیسیٰ بن مینا، بنو زریق کے آزاد کردہ غلام رحمہ اللہ۔ کہا جاتا ہے کہ وہ نافع کے ربیب (پرورش میں) تھے اور نافع نے ان کی قراءت کی عمدگی کی وجہ سے انہیں قالون کا لقب دیا۔',[0,1,2]),
 P('انہوں نے اپنے شیخ (نافع) سے، اور محمد بن جعفر بن ابی کثیر اور ابن ابی الزناد سے روایت کی۔ ان سے ابو زرعہ، ابن دیزیل، اسماعیل قاضی، احمد بن صالح، ابو نشیط، موسیٰ بن اسحاق اور بہت سوں نے روایت کی، اور ان پر ان کے بیٹے احمد، حلوانی، ابو نشیط اور کئی لوگوں نے قراءت کی۔',[3,4,5,6])),
part('احوال اور وفات',
 P('علی بن حسن ہسنجانی نے کہا: وہ سخت بہرے تھے، قاری کے ہونٹوں کو دیکھتے اور (غلطی ہو تو) رد کر دیتے۔ امام ذہبی نے لکھا: ان کی وفات 220 ہجری میں ہوئی اور وہ اسّی سال سے کچھ زیادہ عمر کے تھے۔',[7,8])),
out=[{'replace':877,'ur':'قالون عیسیٰ بن مینا رحمہ اللہ','ar':'قالون عيسى بن ميناء رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/816_qalun.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
