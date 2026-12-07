#!/usr/bin/env python3
"""Writes tools/salaf/bio/698_muhammad_yazid.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1669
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
 P('شہرت: ابو سعید (اور کہا گیا ابو اسحاق) محمد بن یزید خولانی (مولیٰ) واسطی رحمہ اللہ؛ امام، زاہد، حافظ، قراءت کو عمدہ پڑھنے والے۔',[0]),
 P('انہوں نے ایوب ابو العلاء قصاب، اسماعیل بن ابی خالد، عوام بن حوشب، مجالد بن سعید، عاصم بن رجاء بن حیوہ اور ان کے طبقے سے روایت کی۔ ان سے احمد، اسحاق، یحییٰ، سریج بن یونس، محمد بن وزیر، ابو عمار حسین بن حریث، بشر بن مطر اور دوسروں نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال اور وفات',
 P('وکیع نے کہا: اگر کوئی ابدال میں سے ہے تو وہ محمد بن یزید ہیں۔ امام احمد نے کہا: وہ حدیث میں ثبت تھے۔ یحییٰ بن معین، ابو داود اور نسائی نے کہا: ثقہ۔',[3,4,5]),
 P('امام ذہبی نے لکھا کہ ان کی وفات کی تاریخ میں اختلاف ہے: محمد بن وزیر نے کہا: 190 ہجری۔ مطین نے کہا: 191 ہجری۔ اور کہا گیا (جو صحیح ثابت نہیں): 188 ہجری۔ ہم ان میں سے کسی کو ترجیح نہیں دیتے۔',[6,7,8]))
out=[{'replace':755,'ur':'محمد بن یزید خولانی واسطی رحمہ اللہ','ar':'محمد بن يزيد الخولاني الواسطي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/698_muhammad_yazid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
