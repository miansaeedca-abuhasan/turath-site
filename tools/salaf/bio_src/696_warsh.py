#!/usr/bin/env python3
"""Writes tools/salaf/bio/696_warsh.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1663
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
 P('شہرت: ورش، ابو سعید (اور ابو عمرو) عثمان بن سعید بن عبد اللہ بن عمرو قبطی افریقی رحمہ اللہ؛ مصر کے علاقے میں قراءت کے شیخ، آل زبیر کے مولیٰ۔ کہا گیا ہے کہ ان کے دادا کا نام عدی بن غزوان تھا۔ کہا گیا ہے کہ ان کی ولادت 110 ہجری میں ہوئی۔',[0,1,2]),
 P('انہوں نے نافع پر کئی ختم عمدگی سے پڑھے؛ نافع نے ان کے بہت سفید ہونے کی وجہ سے انہیں «ورش» لقب دیا (ورش ایک قسم کا دودھ ہے جو بنایا جاتا ہے)۔ یہ بھی کہا گیا کہ نافع نے ایک پرندے «ورشان» کے نام پر لقب دیا، پھر اسے ہلکا کر دیا گیا۔ وہ اس لقب کو برا نہیں مانتے تھے اور کہتے تھے: نافع میرے استاد ہیں، انہوں نے مجھے یہ نام دیا ہے۔',[3,4]),
 P('امام ذہبی نے لکھا: وہ جوانی میں (حدیث میں) کام کرنے والے تھے، سرخی مائل، نیلی آنکھوں والے، درمیانے قد کے، بھرے جسم کے، چھوٹے کپڑوں والے، عربی زبان کے ماہر تھے، اور قراءت کی سربراہی ان پر ختم ہوئی۔ ان پر احمد بن صالح حافظ، داود بن ابی طیبہ، یوسف ازرق، عبد الصمد بن عبد الرحمن بن قاسم، یونس بن عبد الاعلیٰ اور بہت سے لوگوں نے پڑھا۔',[5,6]))
part('ائمہ کے اقوال اور وفات',
 P('امام ذہبی نے کہا: وہ قراءت کے حروف میں ثقہ اور حجت تھے؛ رہی حدیث تو اس میں ہم نے ان کی کوئی روایت نہیں دیکھی۔ انہوں نے ان کا مکمل ذکر «اخبار القراء» میں کیا ہے۔',[7,8]),
 P('یونس بن عبد الاعلیٰ نے کہا: وہ عمدہ قراءت اور خوب صورت آواز والے تھے؛ جب پڑھتے تو ہمزہ، مد اور تشدید ادا کرتے اور اعراب واضح کرتے، سننے والا اکتاتا نہیں تھا۔ کہا جاتا ہے کہ انہوں نے ایک مہینے میں نافع پر چار ختم پڑھے۔',[9,10]),
 P('ان کی وفات مصر میں 197 ہجری میں ہوئی۔',[11]))
out=[{'replace':753,'ur':'ورش عثمان بن سعید مصری رحمہ اللہ','ar':'ورش عثمان بن سعيد المصري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/696_warsh.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
