#!/usr/bin/env python3
"""Writes tools/salaf/bio/739_yunus_muhammad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1756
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
 P('شہرت: ابو محمد یونس بن محمد مؤدب بغدادی، امام، حافظ، ثقہ رحمہ اللہ۔ ان کے دادا کا نام مسلم ہے۔',[0,1]),
 P('انہوں نے داود بن ابی فرات، شیبان نحوی، حرب بن صفوان کبیر، فلیح بن سلیمان، قاسم بن فضل حدانی، نافع بن عمر جمحی اور دوسروں سے روایت کی۔ ان سے امام احمد بن حنبل، ابو خیثمہ، ابو بکر بن ابی شیبہ، عبد اللہ مسندی، عبد بن حمید، محمد بن عبد اللہ مخرمی، عباس دوری اور دوسروں نے روایت کی۔',[2,3]))
part('ائمہ کے اقوال اور وفات',
 P('یحییٰ بن معین اور دوسروں نے ان کی توثیق کی۔ ابو حاتم نے کہا: صدوق۔ یعقوب بن شیبہ نے کہا: ثقہ ثقہ۔ امام ذہبی نے لکھا کہ صاحبِ «الکمال» کو یہ وہم ہوا کہ انہوں نے عبد الوہاب بن بخت اور عبید اللہ بن عمر سے روایت کی، اور یہ ناممکن ہے۔',[4,5,6,7]),
 P('ان کی وفات کے بارے میں اختلاف ہے: ابو حسان زیادی اور ابن حبان نے کہا: 207 ہجری (ابن حبان نے 9 صفر کا اضافہ کیا)، اور ابن سعد، خلیفہ اور مطین نے کہا: 208 ہجری (ابن سعد نے کہا: منگل کے دن، صفر کی سات تاریخ گزرنے پر)۔ دونوں اقوال مذکور ہیں، ہم ترجیح نہیں دیتے۔',[8,9,10,11]))

out=[{'replace':798,'ur':'یونس بن محمد مؤدب بغدادی رحمہ اللہ','ar':'يونس بن محمد المؤدب البغدادي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/739_yunus_muhammad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
