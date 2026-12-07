#!/usr/bin/env python3
"""Writes tools/salaf/bio/718_zayd_hubab.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1707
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
 P('شہرت: ابو الحسین زید بن حباب بن ریان (کہا گیا: ابن رومان)، عکلی، امام، حافظ، ثقہ، ربانی رحمہ اللہ۔ ان کی پیدائش تقریباً 130 ہجری کے آس پاس ہوئی۔',[0,2]),
 P('انہوں نے اسامہ بن زید لیثی، اسامہ بن زید بن اسلم عمری، ایمن بن نابل، سیف بن سلیمان اور دوسروں سے روایت کی۔ ان سے امام احمد بن حنبل، ابو خیثمہ، محمد بن رافع اور ابو اسحاق جوزجانی سمیت بہت سے لوگوں نے روایت کی۔ وہ طلب علم کے لیے مرو شاہجان اور مصر تک گئے، حتیٰ کہ کہا گیا کہ وہ اندلس بھی گئے۔',[3,4,5]))
part('ائمہ کے اقوال',
 P('علی بن مدینی اور دوسروں نے ان کی توثیق کی۔ بعض حفاظ نے کہا: صالح الحدیث، ان میں کوئی حرج نہیں۔',[6,7]),
 P('امام احمد بن حنبل نے کہا: صاحبِ حدیث، ہوشیار، انہوں نے حدیث کے لیے مصر اور خراسان کا سفر کیا؛ فقر پر کتنے صابر تھے! میں نے ان سے کوفہ میں اور یہاں لکھا۔ نیز کہا کہ انہوں نے حدیث کے لیے اندلس تک سفر کیا۔ (مروذی سے یہی منقول ہے۔)',[8,9,10]),
 P('خطیب بغدادی نے کہا: امام احمد کو یہ گمان ہوا کہ زید نے معاویہ بن صالح سے اندلس میں سنا، جبکہ وہ وہاں کے قاضی تھے؛ یہ وہم ہے اور میرا خیال ہے کہ انہوں نے ان سے مکہ میں سنا۔',[11]),
 P('خطیب نے «السابق واللاحق» میں لکھا: زید بن حباب سے عبد اللہ بن وہب اور یحییٰ بن ابی طالب نے روایت کی اور ان دونوں کی وفات میں 78 سال کا فرق ہے۔',[12]),
 P('علی بن حرب طائی سے مروی ہے: ہم زید بن حباب کے پاس آئے تو ان کے پاس کوئی کپڑا نہ تھا جس میں ہمارے پاس آتے، تو انہوں نے دروازہ ہمارے اور اپنے درمیان آڑ بنا لیا اور اس کے پیچھے سے ہمیں حدیث بیان کی۔ (سیر میں اس روایت کی سند پر حکم مذکور نہیں۔)',[13]),
 P('مطین اور دوسروں نے کہا: وہ 203 ہجری میں فوت ہوئے۔',[14]))
out=[{'replace':777,'ur':'زید بن حباب عکلی رحمہ اللہ','ar':'زيد بن الحباب العكلي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/718_zayd_hubab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
