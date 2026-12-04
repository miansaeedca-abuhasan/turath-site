#!/usr/bin/env python3
"""Writes tools/salaf/bio/324_yala_hakim.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1085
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
 P('یعلیٰ بن حکیم ثقفی رحمہ اللہ، مکی؛ ان کے نام کے ساتھ بخاری، مسلم، ابو داؤد، نسائی اور ابن ماجہ کی علامتیں ہیں۔ امام ذہبی نے انہیں مکی اور ثقہ لکھا ہے، اور وہ بصرہ میں آ بسے۔ وہ عمر بن عبد العزیز کے پاس وفد بن کر گئے۔',[0,3])),
part('اساتذہ اور شاگرد',
 P('انہوں نے سعید بن جبیر، طاؤس، مسلم بن یسار، عمر بن عبد العزیز، عکرمہ اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے قتادہ (اپنی بڑائی کے باوجود)، جریر بن حازم، حماد بن سلمہ، محمد بن ذکوان اور دوسروں نے روایت کی۔',[2])),
part('علماء کے اقوال',
 P('ابو زرعہ اور احمد نے انہیں ثقہ قرار دیا۔ ابو حاتم نے کہا: ان میں کوئی حرج نہیں۔',[4,5])),
part('کچھ واقعات',
 P('حماد بن زید نے کہا: وہ شام میں فوت ہوئے اور اپنی والدہ کو چھوڑ گئے، وہ ایوب کے پاس آتی تھیں، تو ایوب تین دن ان کے دروازے پر بیٹھتے رہے اور وہ ان کے پاس آتیں۔ ہم اس سند پر حکم نہیں لکھتے۔',[6,7]),
 P('جریر بن حازم نے کہا: یعلیٰ نے شام سے مسائل والا ایک بڑا صحیفہ بھیجا اور کہا کہ قتادہ سے پوچھو؛ قتادہ نے کہا کہ مجھ پر بھاری ہے، سعید بن ابی عروبہ سے پوچھو۔ میں نے ایسا کیا، پھر وہ قتادہ کو دکھائے تو انہوں نے صرف دو چیزیں بدلیں۔ ہم اس سند پر حکم نہیں لکھتے۔',[8,9,10]))
out=[{'replace':374,'ur':'یعلیٰ بن حکیم ثقفی رحمہ اللہ','ar':'يعلى بن حكيم الثقفي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/451–452)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/324_yala_hakim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
