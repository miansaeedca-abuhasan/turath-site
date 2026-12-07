#!/usr/bin/env python3
"""Writes tools/salaf/bio/798_amr_salama.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1856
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
 P('شہرت: امام، حافظ، صدوق، ابو حفص عمرو بن ابی سلمہ تنیسی، بنو ہاشم کے موالی میں سے، دمشقی، تنیس میں رہائش اختیار کی تو اسی کی طرف منسوب ہوئے رحمہ اللہ۔',[0]),
 P('انہوں نے اوزاعی، ابو معید حفص بن غیلان، عبداللہ بن علاء بن زبر، صدقہ بن عبداللہ سمین، زہیر بن محمد تمیمی، لیث بن سعد، مالک بن انس، ادریس بن یزید اودی، سعید بن بشیر اور دوسروں سے روایت کی۔ ان سے ان کے بیٹے سعید، امام شافعی، دحیم، عبداللہ بن محمد مسندی، احمد بن صالح، ذہلی، ابن وارہ، محمد بن عبداللہ برقی اور ان کے بھائی احمد، عبداللہ بن محمد بن ابی مریم اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل',
 P('حمید بن زنجویہ نے کہا: جب ہم مصر سے لوٹے تو امام احمد بن حنبل کے پاس گئے، انہوں نے پوچھا: کیا تم عمرو بن ابی سلمہ کے پاس سے گزرے؟ ہم نے کہا: ان کے پاس پچاس احادیث بھی نہیں، باقی مناولہ ہے۔ امام احمد نے کہا: تم مناولہ کو دیکھتے اور اس سے لیتے ہو۔',[3,4]),
 P('ولید بن بکر عمری نے کہا: عمرو بن ابی سلمہ اخبار کے ائمہ میں سے ہیں، ابن وہب کی طرز کے، مالک اور اوزاعی کے اقوال سے انتخاب کرتے ہیں۔',[5]),
 P('امام ذہبی نے فرمایا: ان کی حدیث کتب ستہ میں ہے اور ایک جماعت نے ان کی توثیق کی ہے، اور یحییٰ بن معین نے تنہا انہیں ضعیف کہا ہے۔',[6,7])),
part('وفات',
 P('ان کی وفات 214 ہجری میں ہوئی، اور کہا گیا ہے کہ 213 ہجری میں ہوئی۔ ہم نے ان میں سے کسی ایک کو اختیار نہیں کیا۔',[8,9])),
out=[{'replace':861,'ur':'عمرو بن ابی سلمہ تنیسی رحمہ اللہ','ar':'عمرو بن أبي سلمة التنيسي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/798_amr_salama.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
