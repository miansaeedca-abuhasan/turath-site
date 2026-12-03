#!/usr/bin/env python3
"""Writes tools/salaf/bio/121_saeed_abza.json (Siyar row 822)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=822
S=segs(row(R));PG=locate(S,25)
def fn(sg):
    return '{{سیر اعلام النبلاء، امام ذہبی، 4/481}}'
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
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
vol=4
part('شخصیت کا خلاصہ',
 P('شہرت: سعید بن عبد الرحمن بن ابزیٰ رحمہ اللہ',[0]),
 P('مقام: اہل کوفہ کے علماء اور ثقہ راویوں میں سے',[0]),
 P('ان کی روایتیں تھوڑی ہیں؛ امام ذہبی کی عبارت میں «مقل» ہے۔',[3]),
 P('وفات: ہمارے پڑھے ہوئے ماخذ (سیر) میں ان کی وفات کا سال نہیں ملتا۔',[0,3]))
part('اساتذہ',
 P('وہ اپنے والد عبد الرحمن بن ابزیٰ رحمہ اللہ سے روایت کرتے ہیں۔',[1]))
part('شاگرد',
 P('ان سے روایت کرنے والوں میں ذر ہمدانی، حکم، قتادہ، زبید یامی اور عطاء بن سائب ہیں۔',[2]))
part('ثقاہت اور جرح و تعدیل',
 P('امام ذہبی نے لکھا: وہ علماء کوفہ اور ان کے ثقہ راویوں میں سے ہیں، اور وہ کم روایت کرنے والے ہیں۔',[0,3]))
part('ان کے والد کا ذکر',
 PS('ابن سعد نے ان کے والد عبد الرحمن بن ابزیٰ کے ضمن میں ذکر کیا: حکم بن عتیبہ نے سعید بن عبد الرحمن بن ابزیٰ سے، انہوں نے اپنے والد سے روایت کی، اور وہ نبی صلی اللہ علیہ وسلم کے صحابہ میں سے تھے یا انہوں نے نبی صلی اللہ علیہ وسلم کو دیکھا تھا۔ (ہم اس سند پر حکم نہیں لکھتے۔)',6,'555'),
 PS('ابن سعد نے یہ بھی لکھا کہ عبد الرحمن بن ابزیٰ خزاعہ کے آزاد کردہ تھے اور انہوں نے سیدنا ابو بکر اور سیدنا عمر رضی اللہ عنہما سے بھی روایت کی۔',6,'555'))
out=[{'replace':171,'ur':'سعید بن عبد الرحمن بن ابزیٰ رحمہ اللہ','ar':'سعيد بن عبد الرحمن بن أبزى رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/481)'},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/121_saeed_abza.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts')
