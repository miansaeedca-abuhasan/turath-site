#!/usr/bin/env python3
"""Writes tools/salaf/bio/646_umar_ali_muqaddami.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1575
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
 P('شہرت: ابو حفص عمر بن علی بن عطاء بن مقدم ثقفی (ان کے موالی میں سے) مقدمی بصری رحمہ اللہ، محمد اور عاصم کے والد',[0]),
 P('درجہ: امام، حافظ، حجت؛ مدلس',[0]))
part('اساتذہ اور شاگرد',
 P('وہ ہشام بن عروہ، ابو حازم اعرج، خالد حذاء، اسماعیل بن ابی خالد، ابن اسحاق، اعمش اور ان کے طبقے سے روایت کرتے تھے۔',[1]),
 P('ان سے احمد، عمرو بن علی، ابن المدینی، خلیفہ بن خیاط، احمد بن المقدام، احمد بن عبدہ، حفص بن عمرو ربالی، محمد بن بشار اور بہت سوں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('ابن سعد وغیرہ نے انہیں ثقہ کہا؛ ابن معین نے کہا: ان میں کوئی حرج نہیں؛ ابو حاتم نے کہا: ان سے احتجاج نہیں کیا جاتا۔',[3,4,5]),
 P('محمد بن سعد نے کہا: ثقہ تھے مگر شدید تدلیس کرتے تھے؛ «سمعت» اور «حدثنا» کہتے پھر کچھ دیر خاموش رہتے، پھر کہتے: ہشام بن عروہ، سلیمان اعمش۔ امام ذہبی نے لکھا: اہل صحاح نے ان کی تدلیس کو برداشت کیا اور اس پر راضی رہے۔',[6,7]))
part('وفات',
 P('وہ جمادی الاولیٰ 190 ہجری میں فوت ہوئے۔',[8]))
out=[{'replace':702,'ur':'عمر بن علی مقدمی رحمہ اللہ','ar':'عمر بن علي المقدمي رحمه الله (ت ١٩٠هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/646_umar_ali_muqaddami.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
