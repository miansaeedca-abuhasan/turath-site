#!/usr/bin/env python3
"""Writes tools/salaf/bio/128_khilas.json (Siyar row 829)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=829
S=segs(row(R));PG=locate(S,25)
def fn(sg): return '{{سیر اعلام النبلاء، امام ذہبی، 4/491}}'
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
 P('شہرت: خلاس بن عمرو ہجری رحمہ اللہ؛ علامت (ع)، یعنی ان کی روایت کتبِ ستہ میں ہے۔',[0]),
 P('نسبت: ہجری، بصری۔',[0]),
 P('درجہ: ثقہ؛ محدثین نے صحاح میں ان سے روایت لی ہے۔',[0]),
 P('وفات: جن ماخذ کو ہم نے پڑھا ان میں سال مذکور نہیں۔',[0,5]))
part('اساتذہ',
 P('انہوں نے سیدنا علی، سیدنا عمار، سیدہ عائشہ اور سیدنا ابو ہریرہ رضی اللہ عنہم سے روایت کی۔',[1]),
 PS('ابن سعد نے ان کے اساتذہ میں سیدنا علی اور سیدنا عمار بن یاسر رضی اللہ عنہما کے نام لکھے ہیں۔',9,'149–150'))
part('شاگرد',
 P('ان سے روایت کرنے والوں میں قتادہ، عوف، داود بن ابی ہند اور دوسرے لوگ ہیں۔',[2]))
part('جرح و تعدیل',
 P('امام احمد وغیرہ نے ان کی توثیق کی ہے۔',[3]),
 P('امام ذہبی لکھتے ہیں کہ سیدنا علی رضی اللہ عنہ سے ان کی روایت دراصل ایک کتاب ہے جو انہیں ملی تھی۔',[4]),
 P('امام احمد نے کہا: خلاس نے سیدنا ابو ہریرہ رضی اللہ عنہ سے نہیں سنا۔',[5]))
part('ان کا صحیفہ',
 PS('ابن سعد نے لکھا: وہ پرانے راویوں میں سے اور کثیر الحدیث تھے، ان کے پاس ایک صحیفہ تھا جس سے روایت کرتے تھے۔',9,'149–150'),
 PS('ابن سعد نے ایک روایت نقل کی کہ خلاس نے سیدنا عمار بن یاسر رضی اللہ عنہما سے پوچھا: وتر رات کے شروع میں پڑھوں یا آخر میں؟ انہوں نے کہا: میں تو رات کے شروع میں وتر پڑھ کر سوتا ہوں، پھر جب جاگتا ہوں تو جتنا اللہ چاہے دو دو رکعتیں پڑھتا ہوں۔ ہم اس سند پر حکم نہیں لکھتے۔',9,'149–150'))
out=[{'replace':178,'ur':'خلاس بن عمرو ہجری رحمہ اللہ','ar':'خلاس بن عمرو الهجري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/491)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/128_khilas.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
