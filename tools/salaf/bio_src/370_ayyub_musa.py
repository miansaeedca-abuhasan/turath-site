#!/usr/bin/env python3
"""Writes tools/salaf/bio/370_ayyub_musa.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1146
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
 P('ایوب بن موسیٰ، ابو موسیٰ اموی مکی رحمہ اللہ۔ امام ذہبی نے انہیں امام اور مفتی لکھا ہے۔ ان کے دادا امیر عمرو بن سعید بن عاص اشدق تھے۔ وہ فقیہ اسماعیل بن امیہ کے چچا زاد تھے، اور فقیہ سلیمان بن موسیٰ کے بھائی نہیں تھے جن کا ذکر پہلے آ چکا۔',[0,1,2]),
 P('انہوں نے عطاء بن ابی رباح، مکحول، نافع، عطاء بن مینا اور سعید مقبری سے روایت کی۔ ان سے اوزاعی، روح بن قاسم، شعبہ، ثوری، لیث، عبدالوارث، مالک، ابن عیینہ، ابن علیہ اور بہت سے لوگوں نے روایت کی۔',[3,4]))
part('اہل علم کی رائے',
 P('ابن عیینہ نے کہا: وہ فقیہ اور مفتی تھے۔ احمد اور ابو زرعہ نے کہا: ثقہ۔ ابو حاتم نے کہا: صالح الحدیث۔ علی بن مدینی نے کہا: ان کی تقریباً چالیس احادیث ہیں۔',[5,6,7,8]))
part('وفات',
 P('کہا گیا کہ ان کی وفات 133 ہجری میں ہوئی۔',[9]))
out=[{'replace':420,'ur':'ایوب بن موسیٰ اموی مکی رحمہ اللہ','ar':'أيوب بن موسى الأموي المكي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/135)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/370_ayyub_musa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
