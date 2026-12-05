#!/usr/bin/env python3
"""Writes tools/salaf/bio/430_habib_muallim.json (Siyar row 1217)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1217
S=segs(row(R));PG=locate(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 6/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
part('تعارف',
 P('حبیب معلم بن ابی قریبہ دینار بصری، ابو محمد رحمہ اللہ، معقل بن یسار رضی اللہ عنہ کے آزاد کردہ غلاموں میں سے، بصرہ کے ثقہ راویوں میں سے۔ ان کی کنیت ابو محمد ہے۔ ان کے والد کا نام ابو قریبہ دینار ہے۔ ایک قول ہے کہ وہ حبیب بن زید ہیں، اور ایک قول ہے کہ حبیب بن زائدہ، اور ایک قول ہے کہ حبیب بن ابی بقیہ (امام ذہبی نے کہا: اللہ بہتر جانتا ہے)۔',[0,1,2,8,9,10]),
 P('انہوں نے حسن، عطاء اور عمرو بن شعیب سے روایت کی، اور ان سے حماد بن سلمہ، یزید بن زریع، عبدالوہاب ثقفی، عبدالوارث اور دیگر نے روایت کی۔',[3,4]))
part('ائمہ کے اقوال',
 P('کہا گیا کہ یحییٰ قطان ان سے روایت نہیں کرتے تھے۔ نسائی نے کہا: قوی نہیں۔ احمد بن حنبل نے کہا: ان کی حدیث کتنی صحیح ہے! ابن معین اور ابو زرعہ نے کہا: ثقہ ہیں۔',[5,6,7]))
out=[{'replace':480,'ur':'حبیب معلم رحمہ اللہ','ar':'حبيب المعلم رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/254–255)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/430_habib_muallim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
