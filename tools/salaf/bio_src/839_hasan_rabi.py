#!/usr/bin/env python3
"""Writes tools/salaf/bio/839_hasan_rabi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1916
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
 P('شہرت: امام، حافظ، حجت، عابد، ابو علی حسن بن ربیع بجلی قسری کوفی بورانی رحمہ اللہ۔ ان کی روایت کتب ستہ میں نقل ہوئی ہے۔ امام ذہبی نے انہیں عمل کرنے والے علماء میں اور امام مسلم کے بڑے مشایخ میں شمار کیا۔',[0,8]),
 P('انہوں نے عبید اللہ بن ایاد بن لقیط، حماد بن زید، عبد الجبار بن ورد، ابو الاحوص، شریک، مہدی بن میمون اور دوسروں سے روایت کی۔ ان سے امام بخاری، مسلم، ابو داؤد، باقی ائمہ ایک واسطے سے، ابو زرعہ، ابو حاتم رازی، ابو حازم بن ابی غرزہ اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل',
 P('احمد عجلی نے کہا: ثقہ، صالح، عبادت گزار تھے، چٹائیاں بیچتے تھے۔ ابو حاتم رازی نے کہا: وہ عبداللہ بن ادریس کے سب سے زیادہ قابل اعتماد شاگردوں میں سے تھے۔ ابن سعد نے کہا: وہ عبداللہ بن مبارک کے ساتھیوں میں سے تھے۔ بعض نے کہا: وہ لکڑی اور سرکنڈے بیچتے تھے۔',[3,4,5,7])),
part('وفات',
 P('ان کی وفات رمضان 221 ہجری میں ہوئی۔',[6])),
out=[{'replace':904,'ur':'حسن بن ربیع بجلی رحمہ اللہ','ar':'الحسن بن الربيع البجلي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/839_hasan_rabi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
