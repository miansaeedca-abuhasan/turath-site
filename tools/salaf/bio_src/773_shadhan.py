#!/usr/bin/env python3
"""Writes tools/salaf/bio/773_shadhan.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1815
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
 P('شہرت: امام، حافظ، صدوق، ابو عبد الرحمن اسود بن عامر، شاذان، شامی پھر بغدادی رحمہ اللہ۔ ان کی ولادت بیس سے کچھ اوپر اور سو (ہجری) کے بعد کے سالوں میں ہوئی۔',[0,1]),
 P('انہوں نے ہشام بن حسان، طلحہ بن عمرو، ذواد بن علبہ، جریر بن حازم، شعبہ بن حجاج، سفیان ثوری، عبد العزیز بن ماجشون، حماد بن سلمہ، حماد بن زید اور کئی لوگوں سے سنا۔',[2]),
 P('ان سے احمد بن حنبل، علی بن مدینی، ابو ثور کلبی، عمرو ناقد، عبد اللہ دارمی، یعقوب بن شیبہ، احمد بن ولید فحام، احمد بن خلیل برجلانی، حارث بن ابی اسامہ اور بہت سی مخلوق نے روایت کی۔',[3]),
 P('ابن مدینی اور دوسروں نے انہیں ثقہ کہا، اور قدیم لوگوں میں سے بقیہ بن ولید نے ان سے روایت کی۔',[4]),
 P('ان کی وفات 208 ہجری کے آغاز میں بغداد میں ہوئی۔',[5])),
part('ایک منکر روایت پر امام ذہبی کا حکم',
 P('ان کی سند سے ایک لمبی روایت نقل ہوئی ہے جس کے آغاز میں «میں نے اپنے رب کو دیکھا» ہے۔ امام ذہبی نے فرمایا کہ یہ خبر منکر ہے؛ نہ بخاری کی شرط پر ہے نہ مسلم کی، اور اس کے راوی اگرچہ متہم نہیں مگر خطا اور بھول سے معصوم بھی نہیں۔',[8]),
 P('انہوں نے فرمایا: دلیل سے جو ثابت ہے وہ ممکن ہونے کے باوجود رؤیت کا نہ ہونا ہے، اس لیے ہم اس مسئلے میں توقف کرتے ہیں؛ کیونکہ آدمی کے اسلام کی خوبی یہ ہے کہ وہ بے فائدہ بات چھوڑ دے۔ اگر کوئی بات ثابت ہو تو ہم اسی کے قائل ہیں؛ نہ دنیا میں نبی صلی اللہ علیہ وسلم کے لیے رؤیت ثابت ماننے والے پر سختی کرتے ہیں نہ اس کا انکار کرنے والے پر، بلکہ کہتے ہیں: اللہ اور اس کا رسول بہتر جانتے ہیں؛ البتہ آخرت میں رؤیت کے منکر پر سختی کرتے اور اسے بدعتی کہتے ہیں کیونکہ آخرت میں اللہ کا دیدار بہت سی نصوص سے ثابت ہے۔',[9,10])),
out=[{'replace':836,'ur':'شاذان اسود بن عامر رحمہ اللہ','ar':'شاذان أسود بن عامر رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/773_shadhan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
