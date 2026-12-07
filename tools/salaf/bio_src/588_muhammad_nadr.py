#!/usr/bin/env python3
"""Writes tools/salaf/bio/588_muhammad_nadr.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1460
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
 P('شہرت: محمد بن نضر حارثی کوفی رحمہ اللہ',[0]),
 P('کنیت: ابو عبد الرحمن',[0]),
 P('درجہ: اپنے زمانے میں کوفہ کے سب سے بڑے عبادت گزار',[0]))
part('تعارف، اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: محمد بن نضر ابو عبد الرحمن حارثی کوفی اپنے زمانے میں اہل کوفہ کے عبادت گزار تھے۔',[0]),
 P('انہوں نے امام اوزاعی اور دوسروں سے روایت کی۔',[1]),
 P('ان سے ابن مہدی، خالد بن یزید، جریر بن زیاد اور ابو نصر تمار نے روایت کی، اور ان کے واقعات بیان کیے۔',[2]))
part('ائمہ کے اقوال',
 P('ابو اسامہ نے کہا: وہ اہل کوفہ کے سب سے بڑے عبادت گزاروں میں سے تھے۔',[3]),
 P('ابن مبارک نے کہا: محمد بن نضر جب موت کا ذکر کرتے تو ان کے جوڑ کانپ اٹھتے۔',[6]),
 P('ابو احوص نے کہا: محمد بن نضر نے اپنے اوپر قسم کھائی کہ صرف اتنا ہی سوئیں گے جتنا آنکھ کے غلبے سے سو جائیں۔ ہم اس نقل کی سند پر حکم نہیں لکھتے۔',[7]))
part('ان کے اقوال',
 P('عبد اللہ بن محمد کرمانی نے کہا: میں محمد بن نضر کے پاس گیا اور کہا: لگتا ہے آپ لوگوں کے ساتھ بیٹھنا ناپسند کرتے ہیں؟ انہوں نے کہا: ہاں، مجھے وحشت کیسے ہو، جبکہ اللہ فرماتا ہے: میں اس کا ساتھی ہوں جو مجھے یاد کرے۔ ہم اس نقل کی سند پر حکم نہیں لکھتے۔',[4]),
 P('عبد القدوس بن بکر نے محمد بن نضر سے روایت کیا: علم کی ابتدا کان لگا کر سننا اور خاموش رہنا ہے، پھر اسے یاد کرنا، پھر اس پر عمل کرنا، پھر اسے آگے پہنچانا۔ ہم اس نقل کی سند پر حکم نہیں لکھتے۔',[5]))
out=[{'replace':638,'ur':'محمد بن نضر حارثی کوفی رحمہ اللہ','ar':'محمد بن النضر الحارثي الكوفي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/588_muhammad_nadr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
