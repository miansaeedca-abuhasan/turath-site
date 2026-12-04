#!/usr/bin/env python3
"""Writes tools/salaf/bio/234_ismail_muhajir.json (Siyar row 969)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=969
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
 P('شہرت: ابن ابی مہاجر اسماعیل بن عبید اللہ دمشقی، کنیت ابو عبد الحمید، بنو مخزوم کے مولیٰ۔ امام ذہبی نے انہیں امام کبیر، خلیفہ عبد الملک کے بیٹوں کے معلم فقہ اور ثقہ علماء میں سے لکھا۔ سیر کے متن میں ان کے نام کے ساتھ «خ، م، د، س، ق» کی علامت ہے، یعنی بخاری، مسلم، ابو داؤد، نسائی اور ابن ماجہ میں ان کی روایات ہیں۔',[0]),
 P('ابو مسہر نے کہا: اسماعیل بن عبید اللہ نے معاویہ رضی اللہ عنہ کو پایا جبکہ وہ لڑکے تھے۔',[6]))
part('اساتذہ اور شاگرد',
 P('انہوں نے سائب بن یزید، انس بن مالک، عبد الرحمٰن بن غنم رضی اللہ عنہم، ام الدرداء اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے اوزاعی، سعید بن عبد العزیز اور ایک جماعت نے روایت کی۔ عجلی اور دوسروں نے انہیں ثقہ کہا۔',[2,3]))
part('زہد اور ولایت',
 P('رجاء بن ابی سلمہ نے معن تنوخی سے روایت کیا: میں نے ان سے اور عمر بن عبد العزیز سے زیادہ زاہد کسی کو نہیں دیکھا؛ عمر نے انہیں مغرب (شمالی افریقہ) کا والی بنایا تو وہ وہاں دو سال رہے، ان کے بعد یزید بن ابی مسلم کو والی بنایا گیا۔ '+N,[4]),
 P('شباب نے کہا: اسماعیل کی ولایت میں عام بربر مسلمان ہو گئے، اور وہ اچھی سیرت والے تھے۔',[5]),
 P('کہا گیا: عبد الملک نے ان سے کہا: اے اسماعیل! میرے بیٹے کو پڑھاؤ، اور میں تمہیں قرآن پر کچھ نہیں دوں گا، میں تمہیں نحو پر دوں گا۔ '+N,[7]))
part('وفات',
 P('ان کی وفات 132 ہجری میں ہوئی، یعنی عباسیوں کے تلوار کے ساتھ دمشق میں داخل ہونے سے تین مہینے پہلے۔',[8]))
out=[{'replace':284,'ur':'اسماعیل بن عبیداللہ ابن ابی المہاجر رحمہ اللہ','ar':'إسماعيل بن عبيد الله ابن أبي المهاجر رحمه الله (ت ١٣٢هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/213)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/234_ismail_muhajir.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
