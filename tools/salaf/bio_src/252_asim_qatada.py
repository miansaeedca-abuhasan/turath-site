#!/usr/bin/env python3
"""Writes tools/salaf/bio/252_asim_qatada.json (Siyar row 987)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=987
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
 P('عاصم بن عمر بن قتادہ بن نعمان ظفری، کنیت ابو عمر (اور کہا گیا ہے: ابو عمرو)، انصاری، مدنی تھے۔ امام ذہبی نے انہیں علماء میں سے ایک لکھا ہے۔ وہ مغازی (غزوات) کے ماہر تھے اور ابن اسحاق ان پر بہت اعتماد کرتے تھے۔',[0,1,6]),
 P('ان کے دادا قتادہ بن نعمان رضی اللہ عنہ فضلاء صحابہ میں سے تھے، اور امام ذہبی کہتے ہیں کہ یہ وہی ہیں جن کی آنکھ نبی صلی اللہ علیہ وسلم نے لوٹائی تو وہ اللہ کے حکم سے پہلے جیسی ہو گئی۔ ',[10])),
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے والد، جابر بن عبداللہ، محمود بن لبید، رمیثہ صحابیہ (جو ان کی دادی تھیں) اور انس بن مالک رضی اللہ عنہم سے روایت کی۔',[2,3]),
 P('ان سے بکیر بن اشج، ابن عجلان، ابن اسحاق، عبدالرحمٰن بن سلیمان بن غسیل اور ایک جماعت نے روایت کی۔',[4])),
part('علماء کی رائے اور وفات',
 P('ابو زرعہ، نسائی اور دوسرے ائمہ نے انہیں ثقہ قرار دیا۔',[5]),
 P('ان کی وفات کے سال میں اختلاف ہے: 119 ہجری، 120 ہجری (امام ذہبی کے نزدیک یہی زیادہ صحیح ہے)، اور 126 یا 127 ہجری بھی کہا گیا ہے۔',[7,8,9]))

out=[{'replace':302,'ur':'عاصم بن عمر بن قتادہ رحمہ اللہ','ar':'عاصم بن عمر بن قتادة رحمه الله (ت ١٢٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/240–241)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/252_asim_qatada.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
