#!/usr/bin/env python3
"""Writes tools/salaf/bio/245_yazid_suhayb.json (Siyar row 980)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=980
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
 P('یزید بن صہیب فقیر، کنیت ابو عثمان، کوفی تھے۔ امام ذہبی نے انہیں ثقہ اور کم روایت کرنے والا لکھا ہے۔ ان کی روایات بخاری، مسلم، ابو داؤد، نسائی اور ابن ماجہ میں ہیں۔',[0]),
 P('ان کا لقب "فقیر" اس لیے پڑا کہ انہیں پیٹھ کی ریڑھ (فقار) کی تکلیف تھی۔ وہ امام ابو حنیفہ کے بڑے شیوخ میں سے تھے۔',[6])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عمر، جابر اور ابو سعید خدری رضی اللہ عنہم سے روایت کی۔',[1]),
 P('ان سے حکم، عبدالکریم جزری، جعفر بن برقان، مسعر اور کئی دوسرے حضرات نے روایت کی۔ ان کا ایک وفد عمر بن عبدالعزیز رحمہ اللہ کے پاس بھی گیا۔',[2,3])),
part('علماء کی رائے',
 P('ابن معین اور ابو زرعہ نے انہیں ثقہ قرار دیا، اور ابو حاتم نے کہا: صدوق ہیں۔ سیر میں ان کی وفات کا سال مذکور نہیں، اس لیے ہم کوئی سال نہیں لکھتے۔',[4,5]))

out=[{'replace':295,'ur':'یزید بن صہیب فقیر رحمہ اللہ','ar':'يزيد بن صهيب الفقير رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/227–228)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/245_yazid_suhayb.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
