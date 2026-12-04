#!/usr/bin/env python3
"""Writes tools/salaf/bio/284_talha_nafi.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1024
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
 P('طلحہ بن نافع، کنیت ابو سفیان، اسکاف (جوتے ساز)، واسطی (عراقی) رحمہ اللہ کو امام ذہبی نے «صدوق» لکھا ہے۔ ان کے نام کے ساتھ مسلم اور سنن اربعہ کی علامتیں ہیں، اور بخاری نے ان سے دوسرے راوی کے ساتھ ملا کر روایت لی ہے۔',[0,6])),
part('اساتذہ اور شاگرد',
 P('انہوں نے جابر بن عبد اللہ، ابن عباس، انس بن مالک رضی اللہ عنہم، عبید بن عمیر اور دوسروں سے روایت کی۔ ان سے حصین بن عبد الرحمٰن، اعمش، محمد بن اسحاق، حجاج بن ارطاۃ، شعبہ اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل',
 P('ابو حاتم رازی نے کہا: ابو الزبیر مجھے ان سے زیادہ محبوب ہیں۔ امام احمد بن حنبل اور دوسروں نے کہا: ان میں کوئی حرج نہیں۔ سفیان بن عیینہ نے کہا: ابو سفیان کی جابر سے روایت تو صرف ایک صحیفہ ہے۔ ابو زرعہ سے ان کے بارے میں پوچھا گیا تو کہا: کیا تم چاہتے ہو کہ میں «ثقہ» کہوں؟ ثقہ تو سفیان اور شعبہ ہیں۔ امام ذہبی نے ان اقوال کو جمع کیا ہے؛ ہم ان میں سے کسی ایک پر ترجیح کا حکم نہیں لکھتے۔',[3,4,5,7]))

out=[{'replace':334,'ur':'ابو سفیان طلحہ بن نافع رحمہ اللہ','ar':'طلحة بن نافع أبو سفيان رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/293–294)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/284_talha_nafi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
