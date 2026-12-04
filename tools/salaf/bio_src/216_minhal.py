#!/usr/bin/env python3
"""Writes tools/salaf/bio/216_minhal.json (Siyar row 949)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=949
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
 P('شہرت: منہال بن عمرو، ابو عمرو، اسدی (بنو اسد کے آزاد کردہ غلام)، کوفی۔ سیر کے متن میں ان کے نام کے ساتھ «خ، 4» کی علامت ہے، یعنی صحیح بخاری اور چاروں سنن میں ان کی روایات ہیں۔',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے انس بن مالک، زر بن حبیش، عبد الرحمن بن ابی لیلیٰ، ابو عمر زاذان اور سعید بن جبیر رضی اللہ عنہم و رحمہم اللہ سے روایت کی۔ انہوں نے سعید بن جبیر کو قرآن سنایا (ان پر تلاوت کی)، اور ان پر ابن ابی لیلیٰ وغیرہ نے قرأت پڑھی۔',[1,8,9]),
 P('ان سے حجاج بن ارطاۃ، زید بن ابی انیسہ، منصور، شعبہ، مسعودی، سوار بن مصعب اور ایک بڑی جماعت نے روایت کی۔ کہا گیا ہے کہ سوار نے ان سے اعمش کے واسطے ہی سے روایت کی۔',[2,3]))
part('علماء کے اقوال',
 P('ابن معین اور ان کے علاوہ بعض نے انہیں ثقہ قرار دیا۔ دارقطنی نے کہا: صدوق۔ ابن حزم نے کہا: قوی نہیں۔',[4,5,6]),
 P('کہا گیا ہے کہ شعبہ نے ان سے روایت چھوڑ دی، کیونکہ انہوں نے ان کے گھر سے آلۂ طرب (موسیقی کا ساز) سنا تھا۔ ('+N+')',[3]),
 P('امام ذہبی نے لکھا: قبر کے احوال میں ان کی طویل حدیث میں نکارت اور غرابت ہے، جسے وہ زاذان سے، وہ براء رضی اللہ عنہ سے روایت کرتے ہیں۔',[7]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات 110 اور 119 کے درمیان کے کسی سال (دس سے زائد اور سو ہجری کے بعد، «بضع عشرہ و مائہ») میں ہوئی؛ سال کی تعیین نہیں کی گئی، ہم بھی نہیں کرتے۔',[10]))
out=[{'replace':266,'ur':'منہال بن عمرو اسدی رحمہ اللہ','ar':'المنهال بن عمرو الأسدي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/184)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/216_minhal.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
