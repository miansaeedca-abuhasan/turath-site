#!/usr/bin/env python3
"""Writes tools/salaf/bio/254_ubaydullah_yazid.json (Siyar row 989)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=989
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
 P('عبیداللہ بن ابی یزید مکی بنو کنانہ کے مولیٰ تھے، جو بنو زہرہ کے حلیف تھے۔ امام ذہبی نے لکھا ہے کہ وہ ابن عیینہ کے بڑے شیوخ میں سے تھے، جیسے عمرو بن دینار، زیاد بن علاقہ اور ابو اسحاق۔',[0,4])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عباس، ابن عمر، عبداللہ بن زبیر، حسین رضی اللہ عنہم، سباع بن ثابت، نافع بن جبیر، مجاہد، عقیل بن عمیر اور دوسرے حضرات سے روایت کی۔',[1]),
 P('ان سے ابن جریج، شعبہ، ورقاء، حماد بن زید، سفیان بن عیینہ اور دوسرے حضرات نے روایت کی۔',[2])),
part('علماء کی رائے اور وفات',
 P('علی بن مدینی اور دوسرے ائمہ نے انہیں ثقہ قرار دیا۔',[3,11]),
 P('ابن عیینہ بیان کرتے ہیں: ابن جریج ہمیں عبیداللہ بن ابی یزید سے روایت کرتے اور کہتے: وہ پرانے شیخ ہیں، تو ہمیں گمان ہوتا کہ وہ فوت ہو چکے ہیں۔ ایک دن میں ایک گھر کے دروازے پر تھا کہ ایک شخص نے کہا: ہمارے ساتھ عبیداللہ بن ابی یزید کے پاس چلو۔ میں نے پوچھا: کون؟ اس نے کہا: ایک شیخ جنہوں نے ابن عباس رضی اللہ عنہما سے ملاقات کی۔ میں ان کے ساتھ گیا اور اس دن ان سے احادیث سنیں، پھر ابن جریج کے پاس آیا تو انہوں نے حدیث بیان کی؛ میں نے کہا: میں نے بھی ان سے سنا ہے۔ انہوں نے کہا: تم ان تک پہنچ گئے؟ پھر میں ان کے پاس آتا جاتا رہا یہاں تک کہ وہ فوت ہو گئے۔ '+N,[5,6,7,8,9,10]),
 P('وہ 126 ہجری میں فوت ہوئے اور چھیاسی سال کی عمر پائی۔ امام ذہبی کہتے ہیں: ان کی بعض عالی سندیں ہمیں ملی ہیں۔',[10,12,13]))

out=[{'replace':304,'ur':'عبید اللہ بن ابی یزید مکی رحمہ اللہ','ar':'عبيد الله بن أبي يزيد المكي رحمه الله (ت ١٢٦هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/242)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/254_ubaydullah_yazid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
