#!/usr/bin/env python3
"""Writes tools/salaf/bio/442_yazid_ubayda.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1231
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
 P('یزید بن عبیدہ سکونی، ابن ابی المہاجر رحمہ اللہ، دمشق کے علماء میں سے۔ انہوں نے اپنے والد، مسلم بن مشکم، ابو الاشعث صنعانی اور ایک جماعت سے روایت کی، اور وہ زیادہ روایت کرنے والوں میں نہ تھے۔ ان سے ان کے بیٹے عبدالرحمن، ابوبکر بن ابی مریم، عثمان بن حصن، ولید بن مسلم، ابن شابور اور دیگر نے روایت کی۔',[0,1,2,3]))
part('ان کا قول اور ائمہ کی رائے',
 P('ابن شابور نے کہا: میں نے انہیں کہتے سنا: جو شخص جاننا چاہے کہ اللہ نے اپنی صفت کیسے بیان کی ہے وہ سورۃ الحدید کا ابتدائی حصہ پڑھ لے۔',[4]),
 P('یحییٰ بن معین نے عثمان دارمی کے جواب میں کہا: صدوق ہیں، ان میں کوئی حرج نہیں۔',[5]))
out=[{'replace':492,'ur':'یزید بن عبیدہ سکونی رحمہ اللہ','ar':'يزيد بن عبيدة السكوني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/307–308)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/442_yazid_ubayda.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
