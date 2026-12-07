#!/usr/bin/env python3
"""Writes tools/salaf/bio/628_darawardi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1547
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
 P('شہرت: عبد العزیز بن محمد بن عبید جہنی مدنی دراوردی رحمہ اللہ (ان کے موالی میں سے)',[0]),
 P('کنیت: ابو محمد',[0]),
 P('درجہ: امام، عالم، محدث',[0]),
 P('وفات: 187 ہجری، مدینہ',[18]))
part('نسبت اور ابتدائی حالات',
 P('کہا گیا ہے کہ ان کا اصل خراسان کے ایک گاؤں دراورد کا تھا؛ احمد بن صالح سے منقول ہے کہ وہ اصفہان والوں میں سے تھے اور مدینہ میں اترے۔ کہا جاتا ہے کہ جب وہ کسی کو اندر آنے کو کہتے تو فارسی لفظ «اندرون» کہتے تھے، اس لیے لوگوں نے انہیں دراوردی کا لقب دیا۔',[1,2,3]))
part('اساتذہ اور شاگرد',
 P('انہوں نے صفوان بن سلیم، ابو طوالہ عبد اللہ، یزید بن الہاد، ابو حازم اعرج، ثور بن زید، علاء بن عبد الرحمن، عمرو بن ابی عمرو، سہیل بن ابی صالح، شریک بن ابی نمر، جعفر صادق اور ایک جماعت سے روایت کی۔',[4]),
 P('ان سے شعبہ اور ثوری نے (جو ان سے بڑے ہیں)، اسحاق بن راہویہ، یعقوب دورقی، علی بن خشرم، ابو حذافہ سہمی، احمد بن عبدہ اور بہت سے لوگوں نے روایت کی۔',[5]))
part('ائمہ کے اقوال',
 P('معن بن عیسیٰ نے کہا: دراوردی امیر المومنین بننے کے لائق ہیں۔ ابن معین نے کہا: وہ فلیح بن سلیمان سے زیادہ ثبت ہیں۔ ابو زرعہ نے کہا: حفظ خراب ہے۔ ابو حاتم نے کہا: ان سے حجت نہیں پکڑی جاتی۔',[6,7,8,13]),
 P('احمد نے کہا: دراوردی جب حفظ سے حدیث بیان کرتے تو وہم کرتے، اور جب اپنی کتاب سے بیان کرتے تو ٹھیک ہے۔ امام ذہبی نے کہا: ان کی حدیث اسلام کی چھ کتب میں ہے، البتہ بخاری نے ان سے ایک دوسرے شیخ کے ساتھ ملا کر روایت لی؛ بہر حال ان کی اور ابن ابی حازم کی حدیث حسن کے مرتبے سے نیچے نہیں آتی۔',[12,14]))
part('وفات',
 P('امام ذہبی نے لکھا: دراوردی 187 ہجری میں مدینہ میں فوت ہوئے۔',[18]))
out=[{'replace':684,'ur':'عبد العزیز دراوردی رحمہ اللہ','ar':'عبد العزيز الدراوردي رحمه الله (ت ١٨٧هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/628_darawardi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
