#!/usr/bin/env python3
"""Writes tools/salaf/bio/704_zayd_zarqa.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1680
S=segs(row(R));PG=locate(S)
def fn(sg):
    ps=sorted({PG[i][1] for i in sg});runs=[]
    for p in ps:
        if runs and p==runs[-1][1]+1: runs[-1][1]=p
        else: runs.append([p,p])
    return '{{سیر اعلام النبلاء، امام ذہبی، %d/%s}}'%(PG[sg[0]][0],'، '.join(str(a) if a==b else '%d–%d'%(a,b) for a,b in runs))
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
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
vol=PG[0][0]
part('شخصیت کا خلاصہ',
 P('شہرت: ابو محمد زید بن ابی زرقاء موصلی رحمہ اللہ؛ امام، قدوہ (نمونہ)۔',[0]),
 P('انہوں نے جعفر بن برقان، عیسیٰ بن طہمان، شعبہ بن حجاج، سفیان ثوری اور ان جیسوں سے روایت کی۔ ان سے علی بن سہل، ابو عمیر عیسیٰ بن محمد رملی، محمد بن عبد اللہ بن عمار، علی بن حرب، سعید بن اسد بن موسیٰ اور ان کے بیٹے ہارون بن زید نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال اور ان کا قول',
 P('یحییٰ بن معین نے کہا: ان میں کوئی حرج نہیں، ان کے پاس سفیان کی «جامع» تھی۔ ابن حبان نے «الثقات» میں کہا: وہ غریب روایات لاتے ہیں۔',[3,4]),
 P('ابن عمار نے کہا: میں نے فضل میں زید، معافیٰ اور قاسم جرمی جیسا کوئی نہیں دیکھا۔',[5]),
 P('بشر حافی نے ان سے نقل کیا کہ انہوں نے کہا: میں نے پچاس سال سے کسی سے کوئی چیز نہیں مانگی۔ نیز کہا: جب کسی آدمی کے بال بچے ہوں اور اسے اپنے دین کا خوف ہو تو وہ (فتنے سے) بھاگ جائے۔ امام ذہبی نے کہا: بھاگے، مگر اس شرط کے ساتھ کہ جن کی کفالت اس کے ذمے ہے انہیں ضائع نہ کرے۔',[6,7,8]))
part('وفات',
 P('کہا جاتا ہے کہ انہوں نے جہاد کیا، دشمن نے انہیں قید کر لیا اور وہ قید ہی میں 197 ہجری میں فوت ہوئے۔ یہ بھی کہا گیا کہ 194 ہجری میں فوت ہوئے؛ امام ذہبی نے کہا: پہلا قول زیادہ صحیح ہے۔',[9,10]))
out=[{'replace':761,'ur':'زید بن ابی زرقاء موصلی رحمہ اللہ','ar':'زيد بن أبي الزرقاء الموصلي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/704_zayd_zarqa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
