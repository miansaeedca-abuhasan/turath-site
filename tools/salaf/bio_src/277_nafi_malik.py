#!/usr/bin/env python3
"""Writes tools/salaf/bio/277_nafi_malik.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1018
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
 P('نافع بن مالک بن ابی عامر اصبحی، مدنی، کنیت ابو سہیل رحمہ اللہ کو امام ذہبی نے امام اور فقیہ لکھا ہے۔ ان کے نام کے ساتھ صحاح ستہ کی «ع» کی علامت درج ہے۔ وہ امام مالک بن انس رحمہ اللہ کے چچا تھے، کیونکہ امام ذہبی نے ان سے روایت کرنے والوں میں «ان کے بھتیجے مالک بن انس» لکھا ہے۔',[0,2])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عمر، سہل بن سعد، انس بن مالک رضی اللہ عنہم، سعید بن مسیب اور اپنے والد سے روایت کی، اور اپنے والد سے بہت زیادہ روایت کرنے والے تھے۔',[1]),
 P('ان سے ان کے بھتیجے مالک بن انس، ابن شہاب (جو ان کے ہم عمروں میں سے تھے)، سلیمان بن بلال، اسماعیل بن جعفر، عبد العزیز دراوردی اور دوسروں نے روایت کی۔',[2])),
part('جرح و تعدیل',
 P('امام ذہبی کہتے ہیں کہ امام احمد بن حنبل اور دوسرے محدثین نے انہیں ثقہ قرار دیا۔',[3])),
part('وفات',
 P('امام ذہبی نے لکھا ہے کہ وہ 130 ہجری کے قریب تک زندہ رہے۔ اس سے زیادہ تعین ان کی عبارت میں نہیں۔',[4]))

out=[{'replace':328,'ur':'نافع بن مالک اصبحی رحمہ اللہ','ar':'نافع بن مالك الأصبحي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/283)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/277_nafi_malik.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
