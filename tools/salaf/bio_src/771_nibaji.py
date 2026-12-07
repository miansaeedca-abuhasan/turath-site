#!/usr/bin/env python3
"""Writes tools/salaf/bio/771_nibaji.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1805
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
 P('شہرت: ابو عبد اللہ سعید بن برید صوفی، نباجی رحمہ اللہ۔ قدوہ، عابد، ربانی۔ ان کا کلام اور مواعظ شرف والے ہیں۔ ان سے احمد بن ابی الحواری، احمد بن محمد بن بکر قرشی، محمد بن یوسف اصبہانی، سہل بن عاصم اور دوسروں نے نقل کیا۔',[0,1,2]),
 P('امام ذہبی نے لکھا کہ ان کا «حلیۃ الاولیاء» میں طویل ترجمہ ہے۔',[7]))
part('ان کے اقوال',
 P('انہوں نے کہا: میں نے یہ گمان نہیں کیا کہ کوئی شخص نماز میں ہو اور اس کے کان میں اس کے سوا کچھ پڑے جو اللہ اس سے مخاطب ہو کر کہتا ہے۔',[4]),
 P('انہوں نے کہا: اگر مجھے ایک مقبول دعا دی جائے تو میں فردوس نہ مانگوں بلکہ رضا مانگوں، کیونکہ وہ فردوس کو جلدی حاصل کرنا ہے۔',[5]),
 P('ابن بکر نے کہا: میں نے نباجی کو کہتے سنا: ہمیں چاہیے کہ اپنے بھائیوں کی دعا پر اپنے اعمال سے زیادہ اعتماد کریں؛ اپنے اعمال میں ہمیں کوتاہی کا خوف ہے، اور ان کی دعا میں ہم امید رکھتے ہیں کہ وہ ہمارے لیے مخلص ہوں گے۔',[6]),
 P('ابو نعیم کی ایک روایت میں ان کے مجاب الدعوہ ہونے اور کرامات کا ذکر ہے؛ امام ذہبی نے اس کی سند پر یہاں حکم نہیں لگایا، اس لیے اسے شامل نہیں کیا گیا۔',[3]))
out=[{'replace':834,'ur':'نباجی سعید بن برید رحمہ اللہ','ar':'النباجي سعيد بن بريد رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/771_nibaji.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
