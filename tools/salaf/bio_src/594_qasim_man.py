#!/usr/bin/env python3
"""Writes tools/salaf/bio/594_qasim_man.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1468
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
 P('شہرت: قاسم بن معن بن عبد الرحمن ہذلی مسعودی کوفی رحمہ اللہ',[0]),
 P('کنیت: ابو عبد اللہ',[0]),
 P('درجہ: امام، فقیہ، مجتہد، کوفہ کے قاضی اور اپنے زمانے میں وہاں کے مفتی',[0]),
 P('پیدائش: سو ہجری کے بعد',[1]),
 P('وفات: 175 ہجری',[11]))
part('تعارف، اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: وہ صحابی رسول عبد اللہ بن مسعود رضی اللہ عنہ کے پوتے ہیں، امام ابو عبیدہ بن معن کے بھائی ہیں۔',[0]),
 P('انہوں نے منصور بن معتمر، حصین بن عبد الرحمن، عبد الملک بن عمیر، ہشام بن عروہ، سلیمان اعمش اور دوسروں سے روایت کی۔',[2]),
 P('ان سے عبد الرحمن بن مہدی، ابو نعیم، معلیٰ بن منصور، ابو غسان نہدی، معافیٰ بن سلیمان، عبد اللہ بن ولید عدنی، منجاب بن حارث اور دوسروں نے روایت کی۔',[3]),
 P('نحو کے عالم محمد بن زیاد ابن اعرابی نے ان سے عربی سیکھی، اور مہدی نے انہیں کوفہ کا قاضی بنایا۔',[8]))
part('ائمہ کے اقوال',
 P('امام ذہبی نے لکھا: وہ ثقہ، نحوی، تاریخ کے ماہر اور بڑی شان والے تھے، اور قضا پر کوئی تنخواہ نہیں لیتے تھے؛ یہ بات احمد بن حنبل نے نقل کی۔',[4,5]),
 P('ابو حاتم نے کہا: ثقہ ہیں، لوگوں میں سب سے زیادہ حدیث اور شعر روایت کرنے والے تھے، اور عربی اور فقہ کو سب سے زیادہ جانتے تھے۔',[6]),
 P('امام ذہبی نے لکھا: وہ پاک دامن اور سخت گیر تھے اور امام ابو حنیفہ کے بڑے شاگردوں میں سے تھے۔',[7]),
 P('کہا گیا ہے کہ انہیں اپنے زمانے کا شعبی کہا جاتا تھا۔ امام ذہبی نے لکھا کہ ابو داود اور نسائی نے ان کی تھوڑی سی روایات لی ہیں۔',[9,10]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 175 ہجری میں ہوئی۔',[11]))
out=[{'replace':644,'ur':'قاسم بن معن ہذلی رحمہ اللہ','ar':'القاسم بن معن الهذلي رحمه الله (ت ١٧٥هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/594_qasim_man.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
