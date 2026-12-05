#!/usr/bin/env python3
"""Writes tools/salaf/bio/411_yahya_harith.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1190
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
 P('یحییٰ بن حارث، ابو عمرو غسانی ذماری، پھر دمشقی رحمہ اللہ، امام کبیر، دمشق کی جامع مسجد کے امام اور مقرئین کے شیخ۔ ذمار یمن کی ایک بستی ہے۔ ان کی ولادت معاویہ رضی اللہ عنہ کے دور میں ہوئی۔ ان کی روایت سنن اربعہ میں ہے۔',[0,1,2]),
 P('انہوں نے (عبداللہ) ابن عامر پر قراءت پڑھی، اور ہمیں یہ بھی پہنچا ہے کہ انہوں نے سیدنا واثلہ بن اسقع رضی اللہ عنہ پر قراءت پڑھی اور ان سے روایت کی۔ نیز سعید بن مسیب، ابو سلام اسود، ابو اشعث صنعانی، سالم بن عبداللہ، مکحول اور دیگر سے روایت کی۔ ان پر عراک بن خالد، ایوب بن تمیم، مدرک بن ابی سعد اور ولید بن مسلم نے قراءت پڑھی، اور ان کے ساتھ اوزاعی، سعید بن عبدالعزیز، صدقہ بن خالد، صدقہ سمین، سوید بن عبدالعزیز، یحییٰ بن حمزہ اور ابن شابور نے ان سے روایت کی۔',[3,4,5,6,7]),
 P('وہ قلیل الحدیث تھے۔ ابو حاتم نے کہا: صالح الحدیث ہیں۔ ابن معین نے کہا: ان میں کوئی حرج نہیں۔ ابن سعد نے کہا: ثقہ تھے اور اپنے زمانے میں قراءت کے عالم تھے۔',[8,9,11,12]))
part('حالات',
 P('ایوب بن تمیم نے کہا: وہ بڑھاپے کی وجہ سے امامت کے قابل نہ رہے تو ائمہ کے پیچھے کھڑے ہو کر ان پر (قراءت کی غلطی میں) لقمہ دیتے تھے۔ سوید بن عبدالعزیز نے کہا: میں نے یحییٰ بن حارث سے قرآن کی آیات کی تعداد پوچھی تو انہوں نے ہاتھ سے گن کر بتایا: سات ہزار دو سو چھبیس۔',[13,15]))
part('وفات',
 P('ان کی وفات 145 ہجری میں ہوئی۔ ابن ابی حاتم نے کہا: وہ نوے سال جیے۔',[10,14]))
out=[{'replace':461,'ur':'یحییٰ بن حارث غسانی رحمہ اللہ','ar':'يحيى بن الحارث الغساني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/189–190)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/411_yahya_harith.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
