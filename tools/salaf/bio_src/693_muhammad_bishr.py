#!/usr/bin/env python3
"""Writes tools/salaf/bio/693_muhammad_bishr.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1656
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
 P('شہرت: ابو عبد اللہ محمد بن بشر بن فرافصہ عبدی کوفی رحمہ اللہ؛ حافظ، امام، ثبت۔ ان کی ولادت ہشام بن عبد الملک کی خلافت میں ہوئی۔ احمد بن معدل فقیہ نے کہا: وہ ہمارے چچا زاد ہیں، ہم اور وہ مختار میں جا ملتے ہیں۔',[0,1,2]),
 P('انہوں نے ہشام بن عروہ، اعمش، ابو حیان تیمی، اسماعیل بن ابی خالد، زکریا بن ابی زائدہ، عبید اللہ بن عمر، مجمع بن یحییٰ، محمد بن عمرو، سلام بن ابی عمرہ، حجاج صواف اور کئی دوسروں سے روایت کی؛ اور اترتے اترتے اسحاق بن سلیمان دارمی تک سے روایت کی۔',[3,4]),
 P('ان سے جعفر بن عون (ان کے ساتھی)، علی بن مدینی، اسحاق بن راہویہ، ابو بکر بن ابی شیبہ اور ان کے بھائی عثمان، ابن نمیر، ابو کریب، ابو سعید اشج، ہارون حمال، احمد بن فرات، عبد بن حمید اور بہت سوں نے روایت کی۔',[5]))
part('ائمہ کے اقوال اور وفات',
 P('یحییٰ بن معین اور دوسروں نے انہیں ثقہ قرار دیا۔',[6]),
 P('ابو عبید آجری نے کہا: میں نے ابو داود سے ابن ابی عروبہ سے محمد بن بشر کے سماع کے بارے میں پوچھا تو کہا: وہ کوفہ میں سب سے بڑے حافظ تھے۔',[7]),
 P('ابو نعیم نے کہا: جب ہم مسعر کے جنازے میں نکلے تو میں چلنے میں اونچا ہو رہا تھا اور سوچ رہا تھا کہ لوگ آ کر مجھ سے مسعر کی احادیث پوچھیں گے۔ پھر محمد بن بشر عبدی نے مجھ سے مسعر کی احادیث کا مذاکرہ کیا اور ستر احادیث مجھے ایسی سنائیں جن میں سے میرے پاس صرف ایک تھی۔ (اس روایت کی سند پر سیر میں حکم مذکور نہیں۔)',[8,9]),
 P('بخاری اور دوسروں نے کہا: ان کی وفات 203 ہجری میں ہوئی۔',[10]))
out=[{'replace':750,'ur':'محمد بن بشر عبدی رحمہ اللہ','ar':'محمد بن بشر العبدي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/693_muhammad_bishr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
