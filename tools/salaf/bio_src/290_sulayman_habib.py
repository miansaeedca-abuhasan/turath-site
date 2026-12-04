#!/usr/bin/env python3
"""Writes tools/salaf/bio/290_sulayman_habib.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1031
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
 P('سلیمان بن حبیب محاربی دمشقی دارانی رحمہ اللہ دمشق کے قاضی تھے؛ ان کی کنیت ابو ایوب ہے اور کہا گیا ابو ثابت۔ ان کے نام کے ساتھ بخاری، ابو داود اور ابن ماجہ کی علامات «خ، د، ق» ہیں۔ امام ذہبی نے لکھا: وہ امام اور بڑے مرتبے والے تھے۔',[0,1,4]),
 PS('ابن سعد نے ان کے بارے میں لکھا: وہ قلیل الحدیث تھے۔',9,459)),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو ہریرہ، معاویہ، ابو امامہ باہلی اور اسود بن اصرم رضی اللہ عنہم سے حدیث بیان کی۔',[2]),
 P('ان سے ایوب بن موسیٰ ابو کعب، عبد العزیز بن عمر بن عبد العزیز، اوزاعی، عبد الرحمٰن بن یزید بن جابر اور ایک جماعت نے روایت کی۔',[3])),
part('ائمہ کے اقوال اور قضاء',
 P('ابن معین وغیرہ نے انہیں ثقہ کہا۔ یحییٰ بن معین نے کہا: انہوں نے دمشق میں تیس سال قضاء کی۔ نسائی نے کہا: ان میں کوئی حرج نہیں۔',[5,6,7]),
 P('ابو نعیم نے عبد العزیز بن عمر کے واسطے سے سلیمان بن حبیب سے نقل کیا کہ عمر بن عبد العزیز نے مجھ سے فرمایا: جب تم نے بے وقوفوں کو ان کی قسموں سے معاف کر دیا ہے تو انہیں غلام آزاد کرنے اور طلاق کی قسموں سے معاف نہ کرنا۔ اس روایت کی سند پر ہم حکم نہیں لکھتے۔',[8])),
part('وفات',
 P('واقدی نے کہا: ان کی وفات 126 ہجری میں ہوئی۔',[9]),
 PS('ابن سعد نے بھی لکھا: ان کی وفات 126 ہجری میں ہوئی۔',9,459))

out=[{'replace':340,'ur':'سلیمان بن حبیب محاربی رحمہ اللہ','ar':'سليمان بن حبيب المحاربي رحمه الله (ت ١٢٦هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/309)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/290_sulayman_habib.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
