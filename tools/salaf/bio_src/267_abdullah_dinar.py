#!/usr/bin/env python3
"""Writes tools/salaf/bio/267_abdullah_dinar.json (Siyar row 1002)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1002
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
 P('عبداللہ بن دینار عدوی عمری، ابن عمر رضی اللہ عنہما کے خاندان کے مولیٰ، کنیت ابو عبدالرحمٰن، مدنی تھے۔ امام ذہبی نے انہیں امام، محدث اور حجت لکھا ہے۔ ان کی احادیث تقریباً دو سو ہیں (حافظ احمد بن علی اصبہانی کے مطابق)۔',[0,9])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عمر، انس بن مالک رضی اللہ عنہم، سلیمان بن یسار، ابو صالح سمان اور ایک جماعت سے سنا۔',[1]),
 P('ان سے شعبہ، مالک، سفیان ثوری، ورقاء بن عمر، سلیمان بن بلال، ان کے بیٹے عبدالرحمٰن بن عبداللہ بن دینار، اسماعیل بن جعفر، سفیان بن عیینہ اور بہت سے حضرات نے روایت کی۔',[2])),
part('علماء کی رائے اور وفات',
 P('وہ ابن عمر رضی اللہ عنہما سے نبی صلی اللہ علیہ وسلم کی اس حدیث میں منفرد ہیں کہ آپ نے ولاء (غلام کے حقوق) کو بیچنے اور ہبہ کرنے سے منع فرمایا۔ یہ حدیث بخاری و مسلم میں متفق علیہ ہے۔',[3,4]),
 P('امام ذہبی کہتے ہیں: ابو جعفر عقیلی نے انہیں کتاب الضعفاء میں ذکر کر کے برا کیا؛ انہوں نے کہا کہ مشایخ کی ان سے روایت میں اضطراب ہے، پھر ان کی دو مضطرب الاسناد احادیث ذکر کیں، حالانکہ اس میں عبداللہ کا کوئی قصور نہیں، اضطراب ان سے روایت کرنے والوں سے ہے۔ ایک جماعت نے انہیں ثقہ قرار دیا۔',[5,6,7]),
 P('ان کی وفات 127 ہجری میں ہوئی۔',[8]))

out=[{'replace':317,'ur':'عبد اللہ بن دینار عدوی رحمہ اللہ','ar':'عبد الله بن دينار العدوي رحمه الله (ت ١٢٧هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/253–255)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/267_abdullah_dinar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
