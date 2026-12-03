#!/usr/bin/env python3
"""Writes tools/salaf/bio/137_rabia_luqayt.json (Siyar row 841)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=841
S=segs(row(R));PG=locate(S,25)
def fn(sg): return '{{سیر اعلام النبلاء، امام ذہبی، 4/509}}'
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
 P('شہرت: ربیعہ بن لقیط تجیبی مصری رحمہ اللہ۔',[0]),
 P('نسبت: تجیبی، مصری۔',[0]),
 P('وفات: ہمارے پاس موجود کتابوں میں ان کی وفات کا سال نہیں ملا۔',[0]))
part('اساتذہ',
 P('انہوں نے سیدنا معاویہ، سیدنا عمرو بن العاص اور سیدنا ابن حوالہ رضی اللہ عنہم سے روایت کی۔',[0]))
part('شاگرد',
 P('ان سے ان کے بیٹے اسحاق اور یزید بن ابی حبیب نے روایت کی۔',[1]))
part('علمی مقام',
 P('امام عجلی نے انہیں ثقہ کہا۔',[2]))
part('عام الجماعہ کا واقعہ',
 P('یزید کہتے ہیں: ربیعہ بن لقیط نے مجھے خبر دی کہ وہ عام الجماعہ میں سیدنا عمرو بن العاص رضی اللہ عنہ کے ساتھ تھے، تو ان پر تازہ خون کی بارش ہوئی۔ ربیعہ کہتے ہیں: میں نے برتن رکھا تو وہ بھر گیا۔ لوگوں نے سمجھا کہ قیامت آ گئی اور گھبرا گئے۔ تب سیدنا عمرو رضی اللہ عنہ کھڑے ہوئے، اللہ کی شایانِ شان حمد کی، پھر کہا: لوگو! آپس میں صلح کر لو، اگر یہ دونوں پہاڑ آپس میں ٹکرا جائیں تو تمہیں نقصان نہیں دیں گے۔ امام ذہبی نے اس کی سند پر حکم نہیں لکھا، ہم بھی نہیں لکھتے۔',[3]),
 P('عمرو بن حارث نے یزید کے واسطے سے ان سے اسی کے ہم معنی روایت کیا کہ عراق سے لوٹتے وقت دجلہ کے مقام پر آسمان نے تازہ خون برسایا، لوگوں نے کہا: قیامت! اور باقی اسی طرح ذکر کیا۔',[4]))
out=[{'replace':187,'ur':'ربیعہ بن لقیط تجیبی رحمہ اللہ','ar':'ربيعة بن لقيط التجيبي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/509)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/137_rabia_luqayt.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
