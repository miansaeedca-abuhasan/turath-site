#!/usr/bin/env python3
"""Writes tools/salaf/bio/735_hajjaj_muhammad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1750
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
 P('شہرت: ابو محمد حجاج بن محمد مصیصی، اعور، سلیمان بن مجالد کے آزاد کردہ غلام، اصلاً ترمذ کے، بغداد میں رہے؛ امام، حجت، حافظ رحمہ اللہ۔',[0]),
 P('انہوں نے ابن جریج سے بہت زیادہ اور بہت پختگی کے ساتھ سنا، اور یونس بن ابی اسحاق، حریز بن عثمان، عمر بن ذر، شعبہ، حمزہ زیات اور ان کے طبقے سے بھی۔ ان سے امام احمد بن حنبل، یحییٰ بن معین، اسحاق، ابو خیثمہ، ابو عبیدہ بن ابی سفر، ابو یحییٰ صاعقہ، ہارون حمال، یوسف بن سعید اور دوسروں نے روایت کی۔',[1,2,3]))
part('ائمہ کے اقوال',
 P('امام احمد بن حنبل نے ان کا ذکر کیا تو کہا: وہ کتنے پختہ، ان کی حدیث کتنی صحیح اور حروف کی حفاظت میں کتنے محتاط تھے! اور ان کا مرتبہ بہت بلند بیان کیا اور کہا کہ وہ عربیت کے ماہر تھے۔',[4]),
 P('ابو داود سجستانی نے کہا: امام احمد اور ابن معین حجاج اعور کے پاس سفر کر کے گئے۔ مجھے پہنچا ہے کہ یحییٰ نے ان سے تقریباً پچاس ہزار احادیث لکھیں۔ یحییٰ بن معین نے کہا: وہ ابن جریج کے شاگردوں میں سب سے زیادہ پختہ تھے۔',[5,6,7]),
 P('ابراہیم بن عبد اللہ سلمی نے کہا: حجاج بن محمد سوتے ہوئے بھی عبد الرزاق سے زیادہ قابل اعتماد ہیں جب وہ جاگتے ہوں۔',[8]),
 P('ابن سعد نے کہا: وہ ایک کام سے بغداد آئے، وہ ثقہ تھے ان شاء اللہ، اور بغداد میں ربیع الاول 206 ہجری میں فوت ہوئے۔ نیز کہا کہ آخر عمر میں جب بغداد لوٹے تو ان کے حافظے میں تغیر آ گیا تھا۔ امام ذہبی نے کہا: یہ ایسا تغیر نہیں جو نقصان دے؛ وہ اسی سال کے قریب تھے، ان کی حدیث اسلام کی دواوین میں ہے اور مجھے ان کی کوئی ایسی چیز معلوم نہیں جس کا ان پر انکار کیا گیا ہو۔',[9,10,11,13]))
out=[{'replace':794,'ur':'حجاج بن محمد مصیصی رحمہ اللہ','ar':'حجاج بن محمد المصيصي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/735_hajjaj_muhammad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
