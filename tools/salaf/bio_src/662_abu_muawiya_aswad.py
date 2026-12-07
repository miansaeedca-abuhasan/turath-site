#!/usr/bin/env python3
"""Writes tools/salaf/bio/662_abu_muawiya_aswad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1603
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
 P('شہرت: ابو معاویہ اسود رحمہ اللہ۔ امام ذہبی نے انہیں اللہ کے بڑے اولیاء میں سے لکھا ہے۔',[0]),
 P('انہوں نے سفیان ثوری اور ابراہیم بن ادہم وغیرہما کی صحبت پائی، اور انہیں «ابدال» میں شمار کیا جاتا تھا۔ (یہ شمار کتاب کے الفاظ میں ہے، ہم اس کی تفصیل نہیں لکھتے۔)',[1]),
 P('کہا گیا ہے کہ ان کی بینائی چلی گئی تھی، اور جب وہ مصحف میں تلاوت کا ارادہ کرتے تو اللہ کے حکم سے دیکھ لیتے۔ (یہ «قیل» کی روایت ہے، سند کتاب میں نہیں؛ اس کا کوئی حکم ہم نہیں لکھتے۔)',[2]))
part('ان کے اقوال و احوال',
 P('احمد بن ابی الحواری نے بیان کیا کہ ایک جماعت ان کے پاس آئی اور کہا: ہمارے لیے اللہ سے دعا کیجیے۔ انہوں نے کہا: اے اللہ! مجھے ان کے ذریعے اپنی رحمت دے، اور انہیں میری وجہ سے محروم نہ کر۔',[3,4]),
 P('ابو داود نے کہا: جب علی بن فضیل فوت ہوئے تو ابو معاویہ اسود طرسوس سے فضیل بن عیاض کی تعزیت کے لیے حج پر آئے۔',[8]),
 P('ان کا قول: جس کی فکر دنیا ہو اس کا کل کا غم لمبا ہو جاتا ہے؛ اور جو اپنے سامنے کی چیز (آخرت) سے ڈرتا ہے اس کا دل تنگ ہو جاتا ہے۔ ان کے وعظ اور حکمت کے اقوال بھی ہیں۔',[9]),
 P('احمد بن فضیل عکی نے بیان کیا کہ ابو معاویہ اسود نے جہاد کیا اور ایک قلعے کے محاصرے میں ایک کافر مسلمانوں پر ہر تیر پتھر نشانے پر مارتا تھا؛ لوگوں نے شکایت کی تو انہوں نے آیت پڑھی: ﴿وَمَا رَمَيْتَ إِذْ رَمَيْتَ وَلَكِنَّ اللَّهَ رَمَى﴾ [الأنفال: ١٧]، پھر دعا کر کے تیر چلایا اور وہ گر گیا۔ (یہ جنگ کا واقعہ سند کے ساتھ ہے مگر ہم اس پر حکم نہیں لکھتے۔)',[5,6,7]))
out=[{'replace':718,'ur':'ابو معاویہ اسود رحمہ اللہ','ar':'أبو معاوية الأسود رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/662_abu_muawiya_aswad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
