#!/usr/bin/env python3
"""Writes tools/salaf/bio/617_marhum.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1525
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
 P('شہرت: مرحوم بن عبد العزیز بن مہران اموی عطار بصری رحمہ اللہ، آل معاویہ کے موالی میں سے، عبیس کے والد اور بشر بن عبیس کے دادا',[0]),
 P('کنیت: ابو محمد (ایک قول: ابو عبد اللہ)',[0]),
 P('درجہ: امام، محدث، ثقہ',[0]),
 P('وفات: 187 یا 188 ہجری',[6,7]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ثابت بنانی، ابو عمران جونی، ابو نعامہ سعدی، عبد الرحیم بن زید عمی، اپنے والد عبد العزیز، ابو سمیر حکیم بن خذام، سہل بن عطیہ اور اپنے چچا عبد الحمید بن مہران سے روایت کی، اور نیچے آ کر داود بن عبد الرحمن عطار سے بھی؛ وہ زیادہ روایت کرنے والے نہ تھے۔',[1,2]),
 P('ان سے ثوری نے (جو ان کے شیوخ میں سے ہیں)، خریبی، ابو نعیم، زکریا بن عدی، مسدد، عبدان بن عثمان، علی بن المدینی، ابو بکر بن ابی شیبہ، اسحاق بن راہویہ اور بہت سے لوگوں نے روایت کی۔',[3]))
part('ائمہ کے اقوال',
 P('احمد، ابن معین اور نسائی نے انہیں ثقہ کہا۔ خریبی نے کہا: میں نے بصرہ میں ان سے اور سلیمان بن المغیرہ سے افضل کسی کو نہیں دیکھا۔',[4,5]))
part('وفات',
 P('بخاری نے بشر بن عبیس سے نقل کیا: میرے دادا 188 ہجری میں فوت ہوئے، اور حسن بصری کی وفات کے دن ان کی عمر سات سال تھی۔ ابو داود نے کہا: وہ 187 ہجری میں فوت ہوئے۔ ہم ان میں فیصلہ نہیں کرتے۔',[6,7]))
out=[{'replace':673,'ur':'مرحوم بن عبد العزیز عطار رحمہ اللہ','ar':'مرحوم بن عبد العزيز العطار رحمه الله (ت ١٨٨هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/617_marhum.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
