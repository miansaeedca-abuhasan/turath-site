#!/usr/bin/env python3
"""Writes tools/salaf/bio/803_abu_mughira.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1862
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
 P('شہرت: امام، محدث، صادق، حمص کے مسند، ابو مغیرہ عبد القدوس بن حجاج خولانی حمصی رحمہ اللہ۔ ان کی ولادت تقریباً 130 ہجری میں ہوئی۔',[0,1]),
 P('انہوں نے صفوان بن عمرو، حریز بن عثمان، ارطاۃ بن منذر، ابو بکر بن ابی مریم، عبدہ بنت خالد بن معدان، عفیر بن معدان، امام اوزاعی، عبداللہ بن علاء بن زبر، یزید بن عطاء یشکری اور دوسروں سے روایت کی۔ ان سے امام احمد بن حنبل، ابن معین، ذہلی، سلمہ بن شبیب، اسحاق کوسج، ابو محمد دارمی، احمد بن عبد الرحیم حوطی، محمد بن عوف، محمد بن عبد الملک بن زنجویہ اور دوسروں نے روایت کی۔',[2,3])),
part('جرح و تعدیل',
 P('عجلی نے کہا: ثقہ ہیں۔ ابو حاتم نے کہا: صدوق ہیں۔ امام نسائی نے کہا: ان میں کوئی حرج نہیں۔',[4,5,6]),
 P('ابن زنجویہ نے کہا: میں نے اسحاق بن سلیمان سے زیادہ اللہ سے ڈرنے والا، ابو مغیرہ سے زیادہ خشوع والا، یزید بن ہارون سے زیادہ حافظ، ابو مسہر سے زیادہ عقل مند اور فریابی سے زیادہ پرہیزگار کسی کو نہیں دیکھا۔',[7]),
 P('امام ذہبی نے لکھا: امام بخاری نے ان سے ایک واسطے سے روایت لی، اور باقی ائمہ ستہ نے بھی ایک واسطے سے۔',[9])),
part('وفات',
 P('امام بخاری نے کہا: ابو مغیرہ کی وفات بارہ ہجری میں (یعنی 212 ہجری) ہوئی، اور امام احمد بن حنبل نے ان کی نماز جنازہ پڑھائی۔',[8])),
out=[{'replace':866,'ur':'ابو مغیرہ عبد القدوس خولانی رحمہ اللہ','ar':'أبو المغيرة عبد القدوس الخولاني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/803_abu_mughira.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
