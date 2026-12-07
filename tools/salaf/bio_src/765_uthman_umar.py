#!/usr/bin/env python3
"""Writes tools/salaf/bio/765_uthman_umar.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1797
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
 P('شہرت: ابو محمد عثمان بن عمر بن فارس بن لقیط بن قیس عبدی، بصری رحمہ اللہ، حافظ۔ ان کی کنیت ابو عدی اور ابو عبد اللہ بھی بتائی گئی ہے، اور یہ بھی کہا گیا کہ ان کی اصل بخارا سے ہے۔ ان کی پیدائش 120 ہجری کے بعد ہوئی۔',[0,1,2,3,4]),
 P('انہوں نے ابن عون، ہشام بن حسان، کہمس بن حسن، یونس بن یزید، قرہ بن خالد، علی بن مبارک ہنائی، شعبہ، اسرائیل، عزرہ بن ثابت، اسماعیل بن مسلم عبدی اور دوسروں سے سنا؛ اور ان سے احمد، اسحاق، ابو خیثمہ، فلاس، بندار، ابن مثنیٰ، رمادی، سلیمان بن سیف حرانی، ابو اسحاق جوزجانی، محمد بن عبد اللہ مخرمی اور دوسروں نے روایت کی۔',[5,6]))
part('ائمہ کے اقوال اور وفات',
 P('احمد بن حنبل نے کہا: صالح آدمی، ثقہ۔ ابن معین نے کہا: ثقہ۔ عجلی نے کہا: ثقہ، حدیث میں ثابت قدم۔ ابو حاتم نے کہا: صدوق، یحییٰ بن سعید انہیں پسند نہیں کرتے تھے۔ امام ذہبی نے کہا: یحییٰ بن سعید رجال کے بارے میں بہت سختی کرتے تھے، ورنہ عثمان بن عمر ثقہ ہیں، ان میں کوئی عیب نہیں۔',[7,8,9,10,11]),
 P('عمرو بن علی نے کہا: وہ ربیع الاول 209 ہجری کی تئیس تاریخ کو فوت ہوئے، اور یحییٰ بن حکیم نے کہا: ربیع الاول کے آٹھ دن باقی تھے، 209 ہجری میں۔',[12,13]))
out=[{'replace':827,'ur':'عثمان بن عمر عبدی بصری رحمہ اللہ','ar':'عثمان بن عمر العبدي البصري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/765_uthman_umar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
