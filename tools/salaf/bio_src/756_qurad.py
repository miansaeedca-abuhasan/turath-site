#!/usr/bin/env python3
"""Writes tools/salaf/bio/756_qurad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1782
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
 P('شہرت: ابو نوح عبد الرحمٰن بن غزوان خزاعی (اور کہا گیا ضبی)، ان کے موالی میں سے، لقب «قراد»، بغداد میں مقیم رحمہ اللہ۔ حافظ، امام، صدوق؛ وہ علمائے حدیث میں سے تھے، اور امام ذہبی کے بقول ان کی کچھ روایات قابل انکار ہیں۔',[0]),
 P('انہوں نے عوف اعرابی، یونس بن ابی اسحاق، عکرمہ بن عمار، جریر بن حازم، شعبہ اور ان کے طبقے سے روایت کی۔ ان سے احمد بن حنبل، یحییٰ بن معین، محمد بن سعد، ابراہیم بن یعقوب سعدی، محمد بن عبد اللہ مخرمی، عبد اللہ بن ابی مسرہ مکی، محمد بن سعد عوفی، ابو بکر صاغانی، عباس دوری، حارث بن ابی اسامہ اور بہت سے لوگوں نے روایت کی؛ اور قدیم لوگوں میں سے ابو معاویہ ضریر نے بھی ان سے روایت کی۔',[1,2,3]))
part('ائمہ کے اقوال اور وفات',
 P('مجاہد بن موسیٰ نے کہا: میں نے ابو نوح سے زیادہ تیز سر (جلد باز) کسی شیخ سے نہیں لکھا، وہ تیزی سے بولتے جاتے: «حدثنا شعبہ، حدثنا شعبہ»۔',[4]),
 P('علی بن مدینی اور ابن نمیر نے کہا: ثقہ۔ یحییٰ بن معین نے کہا: ان میں کوئی حرج نہیں۔ احمد بن حنبل نے کہا: وہ مردوں میں سے عقل مند تھے۔',[5,6,7]),
 P('ابن حبان نے کہا: وہ غلطی کرتے تھے، ان کے بارے میں دل میں کھٹک رہتی ہے، کیونکہ انہوں نے لیث عن زہری عن عروہ عن عائشہ کی سند سے غلاموں اور انہیں مارنے کا قصہ روایت کیا۔ امام ذہبی نے کہا: ان کی ایک حدیث قابل برداشت نہیں، جو نبی صلی اللہ علیہ وسلم اور بحیرا کے شام والے قصے کے بارے میں ہے۔',[8,9]),
 P('وہ 207 ہجری میں فوت ہوئے۔ امام بخاری نے ان سے دلیل لی۔',[10,11]))
out=[{'replace':815,'ur':'قُراد عبدالرحمن بن غزوان رحمہ اللہ','ar':'قراد عبد الرحمن بن غزوان رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/756_qurad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
