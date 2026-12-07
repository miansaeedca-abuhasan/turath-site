#!/usr/bin/env python3
"""Writes tools/salaf/bio/639_mutamir.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1563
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
 P('شہرت: ابو محمد معتمر بن سلیمان بن طرخان تیمی بصری رحمہ اللہ، امام ابو المعتمر سلیمان تیمی کے بیٹے؛ وہ بنو مرہ کے موالی میں سے تھے اور تیم میں ٹھہرنے کی وجہ سے ان کی طرف منسوب ہوئے',[0]),
 P('درجہ: امام، حافظ، قدوہ؛ بڑے علماء میں سے',[0,3]),
 P('ولادت 106 ہجری میں بصرہ میں ہوئی۔',[8]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے والد، منصور بن المعتمر، ایوب، حمید، عمرو بن دینار بصری، لیث بن ابی سلیم، فضیل بن میسرہ، اسحاق بن سوید، اشعث بن عبد الملک اور دوسروں سے روایت کی۔',[1]),
 P('ان سے ابن المبارک، عبد الرزاق، قعنبی، اصمعی، یحیی بن یحیی، موسیٰ بن اسماعیل، مسدد، احمد، اسحاق، علی، ابن ابی شیبہ، امیہ بن بسطام اور دوسروں نے روایت کی۔',[4]))
part('ائمہ کے اقوال',
 P('ابن معین نے کہا: ثقہ۔ ابو حاتم نے کہا: ثقہ، صدوق۔ ابن سعد نے کہا: وہ ثقہ تھے۔',[5,6,8]),
 P('معاذ بن معاذ نے کہا: میں نے قرہ بن خالد سے سنا: ہمارے نزدیک معتمر سلیمان تیمی سے کم نہیں ہیں۔',[7]))
part('وفات',
 P('ابن سعد نے کہا: وہ بصرہ میں 187 ہجری میں فوت ہوئے۔ محمد بن محبوب نے کہا کہ محرم 187 ہجری میں فوت ہوئے، اور عمرو بن علی نے کہا کہ صفر 187 ہجری میں فوت ہوئے اور ان کی عمر اکیاسی سال تھی۔',[8,9,10]),
 P('سعید بن عیسیٰ کریزی نے کہا: معتمر اس دن فوت ہوئے جس دن بصرہ میں زبان طلیقی قتل ہوا؛ لوگ کہتے تھے کہ آج لوگوں میں سب سے بڑا عبادت گزار فوت ہوا اور سب سے بڑا چالاک قتل ہوا۔',[11]),
 P('خطیب نے «السابق واللاحق» میں لکھا کہ معتمر سے سفیان ثوری اور حسن بن عرفہ نے روایت کی اور ان دونوں کی وفات کے درمیان چھیانوے سال کا فاصلہ ہے۔ امام ذہبی نے لکھا: آج سب سے بلند سند معتمر کی حدیث «جزء ابن عرفہ» میں ہے۔',[12,13]))
out=[{'replace':695,'ur':'معتمر بن سلیمان تیمی رحمہ اللہ','ar':'معتمر بن سليمان التيمي رحمه الله (ت ١٨٧هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/639_mutamir.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
