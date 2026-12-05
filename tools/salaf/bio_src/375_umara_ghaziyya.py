#!/usr/bin/env python3
"""Writes tools/salaf/bio/375_umara_ghaziyya.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1151
S=segs(row(R));PG=locate(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 6/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
part('تعارف',
 P('عمارہ بن غزیہ بن حارث انصاری، خزرجی، بخاری، مازنی، مدنی رحمہ اللہ۔ امام ذہبی نے انہیں ثقہ راویوں میں سے ایک لکھا ہے۔ ان کی روایت مسلم اور سنن اربعہ میں ہے۔',[0]),
 P('انہوں نے ابو صالح سمان، شعبی، ربیع بن سبرہ، عمرو بن شعیب اور محمد بن ابراہیم تیمی وغیرہ سے روایت کی۔ ان سے بکر بن مضر، سلیمان بن بلال، ابن لہیعہ، اسماعیل بن جعفر، دراوردی، بشر بن مفضل اور ایک جماعت نے روایت کی۔',[1,2]))
part('اہل علم کی رائے',
 P('ابن سعد نے کہا: وہ ثقہ اور کثیر الحدیث ہیں۔ امام مسلم نے ان سے دلیل لی اور امام بخاری نے ان سے استشہاد کیا۔ ابن حزم نے انہیں ضعیف کہا، امام ذہبی کہتے ہیں کہ انہوں نے درست بات نہیں کہی۔',[3]))
part('وفات',
 P('ان کی وفات 140 ہجری میں ہوئی۔',[4]))
out=[{'replace':425,'ur':'عمارہ بن غزیہ انصاری رحمہ اللہ','ar':'عمارة بن غزية الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/139)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/375_umara_ghaziyya.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
