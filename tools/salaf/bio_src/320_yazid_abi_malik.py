#!/usr/bin/env python3
"""Writes tools/salaf/bio/320_yazid_abi_malik.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1079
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
 P('یزید بن عبد الرحمٰن بن ابی مالک ہانی ہمدانی دمشقی رحمہ اللہ، دمشق کے قاضی؛ ان کے نام کے ساتھ ابو داود، نسائی اور ابن ماجہ کی علامت ہے۔ امام ذہبی نے انہیں علامہ لکھا ہے۔ وہ 60 ہجری میں پیدا ہوئے۔',[0,1])),
part('اساتذہ اور شاگرد',
 P('انہوں نے سیدنا ابو ایوب رضی اللہ عنہ سے مرسل روایت کی، اور سیدنا واثلہ بن اسقع، سیدنا انس بن مالک، جبیر بن نفیر، ابن مسیب، ابو ادریس خولانی، سلیمان بن یسار اور دوسروں سے روایت کی۔ ابو مسہر نے کہا: انہوں نے سیدنا انس رضی اللہ عنہ کو دیکھا۔',[2,3,6]),
 P('ان سے ان کے بیٹے خالد، اوزاعی، سعید بن عبد العزیز، سعید بن بشیر، عمرو بن واقد اور دوسروں نے روایت کی۔',[4])),
part('علم اور قضاء',
 P('ابو حاتم نے انہیں ثقہ کہا۔ سعید بن عبد العزیز نے کہا: ہمارے نزدیک قضاء کا یزید بن ابی مالک سے بڑا عالم کوئی نہ تھا، نہ مکحول نہ کوئی اور۔ سعید بن بشیر نے کہا: وہ صاحب کتب تھے، یعنی خط و کتابت میں بلیغ تھے۔',[5,11,9]),
 P('یحییٰ بن معین نے کہا: انہوں نے ہشام بن عبد الملک کے لیے قضاء کی۔ امام ذہبی نے کہا: وہ مکحول کے ساتھ فقہاء میں سے ایک تھے، اور عمر بن عبد العزیز نے انہیں بنو نمیر کو فقہ سکھانے اور قرآن پڑھانے کے لیے بھیجا۔ جب ولید بن یزید خلیفہ بنا تو اس نے انہیں معزول کر کے حارث بن محمد اشعری کو مقرر کیا۔',[7,8,10])),
part('وفات',
 P('ابو عبید نے کہا: ان کی وفات 130 ہجری میں ہوئی؛ ولید بن مسلم نے کہا: وہ 138 ہجری تک باقی رہے۔ ہم ان میں سے کسی ایک کو ترجیح نہیں دیتے۔',[12,13]))
out=[{'replace':370,'ur':'یزید بن عبد الرحمن بن ابی مالک رحمہ اللہ','ar':'يزيد بن عبد الرحمن بن أبي مالك رحمه الله (ت ١٣٠-١٣٨هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/437–438)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/320_yazid_abi_malik.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
