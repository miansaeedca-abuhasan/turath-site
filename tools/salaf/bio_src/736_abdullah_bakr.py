#!/usr/bin/env python3
"""Writes tools/salaf/bio/736_abdullah_bakr.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1751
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
 P('شہرت: ابو وہب عبد اللہ بن بکر بن حبیب سہمی باہلی بصری، بغداد میں مقیم؛ حافظ، حجت رحمہ اللہ۔ ان کی پیدائش ہشام بن عبد الملک کی خلافت میں ہوئی۔',[0,1]),
 P('انہوں نے اپنے والد بکر بن حبیب (جو عربیت کے شیخ تھے)، حمید طویل، ابن عون، سعید بن ابی عروبہ، ہشام بن حسان، حاتم بن ابی صغیرہ، شعبہ اور اس طبقے سے سنا۔ ان سے علی بن مدینی، امام احمد، ابو بکر بن ابی شیبہ، اسحاق کوسج، محمود بن غیلان، عبد اللہ بن منیر، عبد بن حمید اور دوسروں نے روایت کی۔ کہا گیا ہے کہ ابو بکر اثرم نے ان سے ملاقات کی اور ان سے لیا، مگر امام ذہبی نے اسے بعید کہا۔',[2,3,4]))
part('ائمہ کے اقوال اور وفات',
 P('امام احمد بن حنبل اور ایک جماعت نے ان کی توثیق کی۔ وہ فقہاء اور اصحابِ حدیث میں سے ایک تھے۔ انہوں نے کہا: میں نے سعید بن ابی عروبہ سے 141 یا 142 ہجری میں سنا، یعنی ان کے تغیر سے پہلے۔',[5,6,7]),
 P('کہا گیا ہے کہ ابو عمرو بن علاء اور عیسیٰ بن عمر نے «سَطر» اور «سَطَر» کے بارے میں اختلاف کیا تو بکر بن حبیب کو حَکَم بنایا۔ (یہ «قیل» کے صیغے سے ہے۔)',[9]),
 P('کہا گیا ہے کہ وہ محرم 208 ہجری میں فوت ہوئے اور نوّے کے قریب پہنچ چکے تھے۔',[8]))
out=[{'replace':795,'ur':'عبد اللہ بن بکر سہمی رحمہ اللہ','ar':'عبد الله بن بكر السهمي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/736_abdullah_bakr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
