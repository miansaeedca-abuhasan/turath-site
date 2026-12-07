#!/usr/bin/env python3
"""Writes tools/salaf/bio/817_saeed_abi_maryam.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1884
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
 P('شہرت: حافظ، علامہ، فقیہ، دیار مصریہ کے محدث، ابو محمد سعید بن حکم بن محمد بن سالم جمحی (موالی میں سے) مصری رحمہ اللہ۔ ان کی ولادت 144 ہجری میں ہوئی۔',[0,15,16]),
 P('انہوں نے نافع بن عمر جمحی، ابو غسان محمد بن مطرف، محمد بن جعفر بن ابی کثیر، مالک، لیث، سلیمان بن بلال، نافع بن یزید، یحییٰ بن ایوب، اسامہ بن زید بن اسلم، حماد بن زید اور بہت سوں سے روایت کی۔ ان سے امام بخاری، ذہلی، ابو بکر صاغانی، محمد بن عوف، احمد بن عبداللہ عجلی، اسحاق کوسج، اسماعیل سموی، حمید بن زنجویہ، عبید بن عبد الواحد بزار، ابو حاتم اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل',
 P('ابو داؤد نے کہا: ابن ابی مریم میرے نزدیک حجت ہیں۔ ابو حاتم اور دوسروں نے کہا: ثقہ ہیں۔ امام ذہبی نے کہا: وہ ائمہ حدیث میں سے تھے اور ان کی وسعت علم کی وجہ سے ان کی حدیث میں کچھ غرائب آ جاتی ہیں۔',[3,4,5,14]),
 P('عجلی نے کہا: ثقہ ہیں، ان کا ایک لمبا دالان تھا، کوئی آتا اور کھڑا ہو کر سلام کرتا تو وہ جواب دیتے: اللہ تم پر سلامتی نہ کرے، نہ تمہاری حفاظت کرے، اور تمہارے ساتھ ایسا ایسا کرے۔ میں کہتا: یہ کیا؟ تو وہ کہتے: قدری ہے۔ اسی طرح دوسرے کو کہتے، میں پوچھتا تو کہتے: جہمی، خبیث۔ ایک اور آتا تو کہتے: رافضی، اور ہمارا گمان ہے کہ انہوں نے اس کا سلام ضرور لوٹایا ہوگا۔ وہ عقل مند تھے، میں نے مصر میں ان سے اور عبداللہ بن عبد الحکم سے زیادہ عقل مند نہیں دیکھا۔',[6,7,8,9,10])),
part('وفات',
 P('ان کی وفات 224 ہجری میں ہوئی۔',[17])),
out=[{'replace':878,'ur':'سعید بن ابی مریم جمحی رحمہ اللہ','ar':'سعيد بن أبي مريم الجمحي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/817_saeed_abi_maryam.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
