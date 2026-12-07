#!/usr/bin/env python3
"""Writes tools/salaf/bio/606_attaf.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1506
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
 P('شہرت: عطاف بن خالد بن عبد اللہ مخزومی مدنی رحمہ اللہ',[0]),
 P('کنیت: ابو صفوان',[0]),
 P('درجہ: امام، ثقہ مشائخ میں سے ایک',[0]),
 P('وفات: امام مالک کی وفات کے قریب',[12]))
part('اساتذہ اور شاگرد',
 P('انہوں نے نافع، زید بن اسلم، ابو حازم مدینی اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے ابو الیمان، سعید بن ابی مریم، آدم بن ابی ایاس، سعید بن منصور، قتیبہ، ابو مصعب اور دوسروں نے روایت کی۔',[2]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل نے انہیں ثقہ کہا۔ ابو داود نے کہا: ان میں کوئی حرج نہیں۔',[3,4]),
 P('بخاری نے کہا: امام مالک نے ان کی تعریف نہیں کی۔ ابو احمد نے الکنیٰ میں کہا: وہ محدثین کے نزدیک مضبوط نہیں، امام مالک نے ان پر کلام کیا۔ ابو حاتم نے کہا: وہ ایسے مضبوط نہیں۔',[5,6,7]),
 P('امام ذہبی نے لکھا: انہوں نے نافع کے واسطے سے ابن عمر رضی اللہ عنہما سے یہ روایت اکیلے بیان کی کہ نبی صلی اللہ علیہ وسلم نے خراش کا قصاص لیا تھا؛ یہ منکر ہے، البتہ ان سے اس روایت کو صرف مخلد بن مالک نے اکیلے بیان کیا۔ ان کی سو کے قریب احادیث ہیں اور وہ قوت میں فلیح اور ابن ابی حازم کی طرح ہیں۔',[8,9,10]))
part('وفات',
 P('امام ذہبی نے لکھا: ان کی وفات امام مالک کی وفات کے قریب ہوئی۔ یحییٰ بن بکیر نے کہا: میں امام مالک سے بڑا ہوں، میں 91 ہجری میں پیدا ہوا؛ یہ بات عطاف کی عمر کے بارے میں سن کر نقل ہوئی ہے، اس پر ہم کوئی حکم نہیں لکھتے۔',[11,12]))
out=[{'replace':660,'ur':'عطاف بن خالد مخزومی مدنی رحمہ اللہ','ar':'العطاف بن خالد المخزومي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/606_attaf.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
