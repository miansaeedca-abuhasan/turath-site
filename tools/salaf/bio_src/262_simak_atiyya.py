#!/usr/bin/env python3
"""Writes tools/salaf/bio/262_simak_atiyya.json (Siyar row 997)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=997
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
 P('سماک بن عطیہ مربدی بصری تھے۔ امام ذہبی نے انہیں ثقہ اور کم روایت کرنے والا لکھا ہے، اور وہ جوانی میں فوت ہوئے۔ ان کی روایات بخاری، مسلم اور ابو داؤد میں ہیں، اور کتب میں ان کی دو احادیث ہیں۔',[0,5])),
part('اساتذہ اور شاگرد',
 P('انہوں نے حسن (بصری) اور ایوب (سختیانی) سے روایت کی اور ایوب سے پہلے فوت ہو گئے۔ ان سے حرب بن میمون اور حماد بن زید نے روایت کی۔',[1,2,3])),
part('علماء کی رائے',
 P('نسائی نے انہیں ثقہ قرار دیا۔ امام ذہبی نے لکھا ہے کہ یہ چاروں سماک ہم عصر اور مضبوط ہیں، اور "تہذیب الکمال" میں ان کے سوا اس نام کا کوئی اور راوی نہیں۔',[4,6,7]))

out=[{'replace':312,'ur':'سماک بن عطیہ مربدی رحمہ اللہ','ar':'سماك بن عطية المربدي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/250)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/262_simak_atiyya.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
