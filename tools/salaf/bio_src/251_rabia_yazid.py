#!/usr/bin/env python3
"""Writes tools/salaf/bio/251_rabia_yazid.json (Siyar row 986)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=986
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
 P('ربیعہ بن یزید، کنیت ابو شعیب، ایادی، دمشقی، جو "قصیر" (چھوٹے قد والے) کے نام سے مشہور ہیں۔ امام ذہبی نے انہیں امام اور قدوہ لکھا ہے۔ ان کی عمر اسّی سال کے لگ بھگ تھی۔ کہا گیا ہے کہ ان کا گھر باب الفرادیس کی طرف تھا۔',[0,2,7])),
part('اساتذہ اور شاگرد',
 P('انہوں نے واثلہ بن اسقع رضی اللہ عنہ، جبیر بن نفیر، ابو ادریس خولانی اور ایک جماعت سے روایت کی۔ کہا گیا ہے کہ انہوں نے معاویہ رضی اللہ عنہ سے بھی سنا۔',[1,3]),
 P('ان سے حیوہ بن شریح مصری، اوزاعی، معاویہ بن صالح، سعید بن عبدالعزیز، فرج بن فضالہ اور دوسرے حضرات نے روایت کی۔',[4])),
part('عبادت اور اقوال',
 P('فرج بن فضالہ نے کہا: ربیعہ کو عبادت میں مکحول پر فضیلت دی جاتی تھی۔ سعید بن عبدالعزیز نے کہا: ہمارے ہاں عبادت میں ان سے اور مکحول سے بہتر سیرت والا کوئی نہ تھا۔',[5,6]),
 P('ابو مسہر عبدالرحمٰن بن عامر کے واسطے سے ربیعہ کا قول نقل کرتے ہیں: چالیس سال سے ظہر کی اذان کبھی نہیں ہوئی مگر میں مسجد میں ہوتا تھا، سوائے اس کے کہ بیمار یا مسافر ہوتا۔ '+N,[8]),
 P('امام دارقطنی نے کہا: ربیعہ، جو قصیر کے نام سے معروف ہیں، ان کی روایت "اعتبار" کے طور پر لی جاتی ہے۔',[9])),
part('شہادت',
 P('مروان بن محمد طاطری کہتے ہیں: ربیعہ قصیر کلثوم بن عیاض کے ساتھ غزوہ کے لیے نکلے تو بربروں نے انہیں 123 ہجری میں شہید کر دیا۔ ابو مسہر غسانی نے کہا: ربیعہ افریقیہ میں شہید ہوئے۔',[10,11]))

out=[{'replace':301,'ur':'ربیعہ بن یزید ایادی رحمہ اللہ','ar':'ربيعة بن يزيد الإيادي رحمه الله (ت ١٢٣هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/239–240)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/251_rabia_yazid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
