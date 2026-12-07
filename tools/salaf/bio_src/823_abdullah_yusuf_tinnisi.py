#!/usr/bin/env python3
"""Writes tools/salaf/bio/823_abdullah_yusuf_tinnisi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1895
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
 P('شہرت: شیخ، امام، حافظ، متقن، ابو محمد عبداللہ بن یوسف کلاعی دمشقی، پھر تنیسی رحمہ اللہ۔',[0]),
 P('انہوں نے سعید بن عبد العزیز، عبد الرحمٰن بن یزید بن جابر، سعید بن بشیر، مالک، لیث، معاویہ بن یحییٰ طرابلسی، عبداللہ بن سالم حمصی، یحییٰ بن حمزہ، صدقہ بن خالد، محمد بن مہاجر، ولید بن محمد اور دوسروں سے روایت کی۔ ان سے امام بخاری، یحییٰ بن معین، ذہلی، ابو اسحاق جوزجانی، اسماعیل سموی، ابو حاتم، یعقوب فسوی، احمد بن عبد الواحد بن عبود، یحییٰ بن عثمان بن صالح، ابو یزید قراطیسی، اسحاق بن سیار نصیبی اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل',
 P('یحییٰ بن معین نے کہا: موطا میں لوگوں میں سب سے ثبت عبداللہ بن یوسف اور قعنبی ہیں۔ انہوں نے یہ بھی کہا: روئے زمین پر موطا میں ان سے زیادہ قابل اعتماد کوئی باقی نہیں رہا، اس سے مراد عبداللہ بن یوسف ہیں۔',[3,4,5]),
 P('امام بخاری نے کہا: وہ اہل شام میں سب سے ثبت لوگوں میں سے تھے۔ ابو مسہر نے کہا: انہوں نے میرے ساتھ 166 ہجری میں موطا سنی۔ ابو حاتم اور دوسروں نے کہا: ثقہ ہیں۔ ابن عدی نے کہا: صدوق، نیک اور فاضل ہیں۔ ابن یونس نے کہا: ثقہ، حسن الحدیث ہیں اور ان کے پاس امام مالک سے مسائل بھی ہیں۔',[6,7,8,9,11])),
part('وفات',
 P('احمد بن برقی اور دوسروں نے کہا: ان کی وفات 218 ہجری میں ہوئی۔',[10])),
out=[{'replace':888,'ur':'عبداللہ بن یوسف تنیسی رحمہ اللہ','ar':'عبد الله بن يوسف التنيسي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/823_abdullah_yusuf_tinnisi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
