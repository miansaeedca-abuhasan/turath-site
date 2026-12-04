#!/usr/bin/env python3
"""Writes tools/salaf/bio/250_ghaylan.json (Siyar row 985)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=985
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
 P('غیلان بن جریر، کنیت ابو یزید، ازدی، معولی، بصرہ کے رہنے والے تھے۔ امام ذہبی نے انہیں امام اور ثقہ لکھا ہے۔',[0])),
part('اساتذہ اور شاگرد',
 P('انہوں نے انس بن مالک رضی اللہ عنہ، عبداللہ بن معبد زمانی، زیاد بن رباح اور ابو بردہ بن ابی موسیٰ سے روایت کی۔',[1]),
 P('ان سے ایوب سختیانی، جریر بن حازم، شعبہ، حماد بن زید، مہدی بن میمون، ابو ہلال محمد بن سلیم اور دوسرے حضرات نے روایت کی۔',[2])),
part('وفات',
 P('ان کی وفات 129 ہجری میں ہوئی۔ امام ذہبی نے اسی سال فوت ہونے والوں میں فراس بن یحییٰ ہمدانی (کوفہ میں)، یحییٰ بن ابی کثیر (یمامہ میں)، مطر وراق، سالم ابو النضر مدنی، خالد بن ابی عمران (افریقیہ کے قاضی)، علی بن زید بن جدعان اور قیس بن حجاج سلفی کا بھی ذکر کیا ہے۔ ابن سعد میں ان کی صرف سند میں آمد ہمیں ملی، الگ تذکرہ نہیں۔',[3,4]))

out=[{'replace':300,'ur':'غیلان بن جریر رحمہ اللہ','ar':'غيلان بن جرير رحمه الله (ت ١٢٩هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/239)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/250_ghaylan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
