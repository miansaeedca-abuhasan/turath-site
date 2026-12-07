#!/usr/bin/env python3
"""Writes tools/salaf/bio/674_muhammad_yusuf.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1622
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
 P('شہرت: ابو عبد اللہ محمد بن یوسف بن معدان اصبہانی رحمہ اللہ؛ زاہد، عابد، قدوہ، «عروس الزہاد» (زاہدوں کے دلہا) کے لقب سے معروف۔',[0]),
 P('ان کی صرف ایک حدیث ہے اور وہ منکر ہے (امام ذہبی کا حکم)۔ انہوں نے یونس بن عبید، اعمش، ابان اور حمادین سے آثار روایت کیے۔',[1,2]),
 P('ان سے ابن مہدی، قطان، ابن المبارک، شاذکونی، زہیر بن عباد، صالح بن مہران اور دوسروں نے روایت کی۔ وہ حافظ ابو نعیم کے والد کی طرف سے دادوں میں سے ہیں۔',[3,4]))
part('ائمہ کے اقوال',
 P('ابن المبارک ان کے پاس آتے اور ان سے محبت رکھتے تھے۔',[4]),
 P('یحییٰ قطان نے کہا: میں نے ان سے بہتر کسی کو نہیں دیکھا؛ ان کے سامنے ثوری کا ذکر ہوا تو کہا: یہ ایک چیز ہے اور وہ ایک چیز۔',[5]))
part('عبادت اور رباط',
 P('وہ اپنا پہلو (بستر پر) نہیں رکھتے تھے، سرحد پر رباط کیا اور ابو اسحاق فزاری کی قبر کی زیارت کی؛ اصبہان سے ہر سال ستر دینار آتے جن سے وہ حج کرتے اور پھر سرحد پر لوٹ جاتے۔ (سال وفات ان ماخذ میں مذکور نہیں۔)',[6]))
out=[{'replace':730,'ur':'محمد بن یوسف اصبہانی رحمہ اللہ','ar':'محمد بن يوسف الأصبهاني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/674_muhammad_yusuf.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
