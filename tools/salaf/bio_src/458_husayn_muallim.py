#!/usr/bin/env python3
"""Writes tools/salaf/bio/458_husayn_muallim.json (Siyar row 1248)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1248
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
 P('حسین معلم، ابو عبداللہ حسین بن ذکوان عوذی بصری، مؤدب (استاد) رحمہ اللہ۔',[0]),
 P('انہوں نے عبداللہ بن بریدہ، عطاء بن ابی رباح، بدیل بن میسرہ، عمرو بن شعیب، یحییٰ بن ابی کثیر، قتادہ اور دوسروں سے حدیث بیان کی۔',[1]),
 P('ان سے ابراہیم بن طہمان، عبداللہ بن مبارک، غندر، عبدالوارث بن سعید، یحییٰ بن سعید قطان، یزید بن زریع، روح بن عبادہ اور دیگر نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('ابو حاتم رازی، نسائی اور (دوسرے) لوگوں نے ان کی توثیق کی۔',[3]),
 P('عقیلی نے انہیں اپنی کتاب «الضعفاء» میں بغیر کسی دلیل کے ذکر کیا اور کہا: وہ حدیث میں مضطرب ہیں۔',[4]),
 P('ابو بکر بن خلاد نے کہا: میں نے یحییٰ بن سعید قطان سے سنا، حسین معلم کا ذکر ہوا تو انہوں نے کہا: ان میں اضطراب ہے۔',[5]),
 P('امام ذہبی نے لکھا: یہ شخص ثقہ ہیں اور صحیحین کے دونوں مؤلفین نے ان سے دلیل لی ہے۔ عقیلی نے ان کی ایک ہی حدیث ذکر کی جسے انہوں نے متصل بیان کیا اور دوسرے حفاظ نے مرسل؛ تو کیا ہوا؟ ثقہ کی شرط یہ نہیں کہ وہ کبھی غلطی نہ کرے، شعبہ اور مالک نے بھی غلطی کی ہے۔ حسین معلم ان لوگوں میں سے ہیں جن کی توثیق یحییٰ بن معین اور ان سے پہلے کے لوگوں نے کی، اور وہ حدیث کے بڑے ائمہ میں سے ہیں۔',[6,8]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات ایک سو پچاس ہجری کے لگ بھگ ہوئی۔',[7]))
out=[{'replace':508,'ur':'حسین معلم بن ذکوان عوذی رحمہ اللہ','ar':'حسين المعلم بن ذكوان العوذي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/345–346)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/458_husayn_muallim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
