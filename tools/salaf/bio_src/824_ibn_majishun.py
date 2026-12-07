#!/usr/bin/env python3
"""Writes tools/salaf/bio/824_ibn_majishun.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1896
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
 P('شہرت: علامہ، فقیہ، مدینہ کے مفتی، ابو مروان عبد الملک بن امام عبد العزیز بن عبداللہ بن ابی سلمہ ماجشون تیمی (موالی میں سے) مدنی مالکی، امام مالک کے شاگرد رحمہ اللہ۔',[0]),
 P('انہوں نے اپنے والد، اپنے ماموں یوسف بن یعقوب ماجشون، مسلم زنجی، مالک، ابراہیم بن سعد اور ایک جماعت سے روایت کی۔ ان سے ابو حفص فلاس، محمد بن یحییٰ ذہلی، عبد الملک بن حبیب فقیہ، زبیر بن بکار، یعقوب فسوی، سعد بن عبداللہ بن عبد الحکم اور دوسروں نے روایت کی۔',[1,2])),
part('علمی مقام',
 P('مصعب بن عبداللہ نے کہا: وہ اپنے زمانے میں اہل مدینہ کے مفتی تھے۔ ابن عبد البر نے کہا: فقیہ، فصیح تھے، اپنے زمانے میں فتویٰ ان پر اور ان سے پہلے ان کے والد پر گھومتا تھا، اور وہ نابینا تھے۔ کہا گیا کہ وہ آخر عمر میں نابینا ہوئے۔ ابن عبد البر نے یہ بھی ذکر کیا کہ انہیں غنا سننے کا بہت شوق تھا۔',[3,4,5,6]),
 P('احمد بن معذل فقیہ نے کہا: جب بھی مجھے یاد آتا ہے کہ مٹی عبد الملک بن ماجشون کی زبان کو کھا لے گی تو دنیا میری نظر میں چھوٹی ہو جاتی ہے۔ یحییٰ بن اکثم نے کہا: عبد الملک ایسا سمندر تھے جسے ڈولیاں گدلا نہیں کرتیں۔',[7,10]),
 P('ابو داؤد نے کہا: وہ حدیث کو نہیں سمجھتے تھے، یعنی اس کے شہسواروں میں سے نہ تھے، ورنہ ذاتی طور پر ثقہ ہیں۔',[9])),
part('وفات',
 P('ان کی وفات 213 ہجری میں ہوئی، اور کہا گیا: 214 ہجری میں۔ ہم نے ان میں سے کسی ایک کو اختیار نہیں کیا۔',[11,12])),
out=[{'replace':889,'ur':'ابن ماجشون عبد الملک بن عبد العزیز رحمہ اللہ','ar':'ابن الماجشون عبد الملك بن عبد العزيز رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/824_ibn_majishun.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
