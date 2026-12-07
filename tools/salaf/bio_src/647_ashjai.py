#!/usr/bin/env python3
"""Writes tools/salaf/bio/647_ashjai.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1576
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
 P('شہرت: ابو عبد الرحمن عبید اللہ بن عبید الرحمن (اور کہا گیا: عبد الرحمن) اشجعی کوفی، بغداد میں مقیم رحمہ اللہ',[0]),
 P('درجہ: حافظ، ثبت، امام',[0]),
 P('وہ کوفہ کے تھے مگر وفات تک بغداد میں رہے۔',[6]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ہشام بن عروہ، محمد بن عمرو بن علقمہ، اسماعیل بن ابی خالد، عبد الملک بن سعید بن ابجر، مجمع بن یحیی انصاری، ہارون بن عنترہ اور دوسروں سے روایت کی۔',[1]),
 P('ان سے ابن المبارک، ابو النضر ہاشم، عبد الرحمن بن غزوان قراد، احمد بن حنبل، یحیی بن معین، ابو خیثمہ، عثمان بن ابی شیبہ اور دوسروں نے روایت کی۔',[2]),
 P('اشجعی نے خود کہا: میں نے سفیان ثوری سے تیس ہزار حدیث لکھی۔ ابن سعد نے کہا کہ انہوں نے ثوری کی کتابیں اپنی اصل شکل میں روایت کیں اور ان سے «الجامع» روایت کی گئی۔',[3,5,20]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل نے سفیان کے شاگردوں کے بارے میں کہا: یحیی القطان، وکیع، عبد الرحمن، پھر اشجعی۔ اور کہا: وہ مجلس میں لکھتے تھے، اسی سے ان کی حدیث صحیح ہوئی۔',[8,9]),
 P('ابن معین نے کہا: اشجعی ثقہ، مامون ہیں؛ اور کہا: کوفہ میں سفیان کو اشجعی سے زیادہ جاننے والا کوئی نہ تھا۔ ایک اور روایت میں کہا: ثقہ، صالح۔ نسائی نے کہا: ثقہ۔',[11,14,15,17]),
 P('قبیصہ نے کہا: جب سفیان فوت ہوئے تو لوگوں نے اشجعی سے کہا کہ سفیان کی جگہ بیٹھیں، انہوں نے انکار کیا یہاں تک کہ زائدہ سے بات کی گئی تو وہ بیٹھے۔ (سند کے حکم کے بغیر نقل کیا گیا۔)',[7]))
part('وفات',
 P('ابو داود نے کہا: اشجعی 182 ہجری کے آغاز میں فوت ہوئے۔',[19]))
out=[{'replace':703,'ur':'عبید اللہ اشجعی رحمہ اللہ','ar':'عبيد الله الأشجعي رحمه الله (ت ١٨٢هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/647_ashjai.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
