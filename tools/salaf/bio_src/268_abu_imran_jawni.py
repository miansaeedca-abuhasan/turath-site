#!/usr/bin/env python3
"""Writes tools/salaf/bio/268_abu_imran_jawni.json (Siyar row 1003)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1003
S=segs(row(R));PG=locate(S,60)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 5/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
N='ہم اس سند پر حکم نہیں لکھتے۔'
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})




























part('شخصیت کا خلاصہ',
 P('ابو عمران جونی عبدالملک بن حبیب بصری کو امام ذہبی نے امام اور ثقہ لکھا ہے۔ انہوں نے عمران بن حصین رضی اللہ عنہ کو دیکھا۔ ان کی حدیث صحاح ستہ میں ہے۔',[0,1,5])),
part('اساتذہ اور شاگرد',
 P('انہوں نے جندب بجلی، انس بن مالک رضی اللہ عنہ، عبداللہ بن صامت، ابو بکر بن ابی موسیٰ اور ایک جماعت سے روایت کی۔',[2]),
 P('ان سے شعبہ، دونوں حماد، ابان عطار، سہیل بن ابی حزم، عبدالعزیز بن عبدالصمد عمی اور دوسرے حضرات نے روایت کی۔',[3])),
part('علماء کی رائے اور اقوال',
 P('یحییٰ بن معین اور دوسرے ائمہ نے انہیں ثقہ قرار دیا۔',[4]),
 P('ابو سعید بن اعرابی کہتے ہیں: ان پر حکمت کا کلام غالب تھا، اور وہ کہتے: خدا کی قسم! اگر ہم نے ضائع کیا تو اللہ کے کچھ بندے ایسے ہیں جنہوں نے اپنی خواہشات پر اللہ کی اطاعت کو ترجیح دی۔ وہ یہ بھی کہتے: اللہ ہم پر اور تم پر اپنی آزمائش جاری فرمائے اور ہمارے دلوں کو ایسے وطن بنا دے جو اس کی طرف شوق رکھیں۔ '+N,[6,7])),
part('وفات',
 P('کہا گیا کہ ان کی وفات 123 ہجری میں ہوئی، اور یہ بھی کہا گیا کہ 128 ہجری میں بڑی عمر میں فوت ہوئے۔ ہم کسی ایک قول کو ترجیح نہیں دیتے۔',[8,9]))

out=[{'replace':318,'ur':'ابو عمران جونی عبدالملک بن حبیب رحمہ اللہ','ar':'أبو عمران الجوني عبد الملك بن حبيب رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/255–256)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/268_abu_imran_jawni.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
