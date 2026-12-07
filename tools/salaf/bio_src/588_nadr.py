#!/usr/bin/env python3
"""Writes tools/salaf/bio/588_nadr.json (Siyar row 1456)."""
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
def part(h,*ps): parts.append({"h":h,"p":list(ps)})
vol=PG[0][0]

part('شخصیت کا خلاصہ',
 P('شہرت: محمد بن نضر حارثی کوفی رحمہ اللہ',[0]),
 P('کنیت: ابو عبد الرحمن',[0]),
 P('درجہ: اپنے زمانے میں کوفہ کے سب سے بڑے عابد',[0]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اوزاعی وغیرہ سے روایت کی۔',[1]),
 P('ان سے ابن مہدی، خالد بن یزید، جریر بن زیاد اور ابو نصر تمار نے روایت کی، اور کچھ حکایات بھی نقل کیں۔',[2]))
part('عبادت اور اقوال',
 P('ابو اسامہ نے کہا: وہ اہل کوفہ میں سب سے زیادہ عبادت گزار لوگوں میں سے تھے۔',[3]),
 P('عبد اللہ بن محمد کرمانی نے کہا: میں محمد بن نضر کے پاس گیا اور کہا: لگتا ہے آپ لوگوں کی مجلس سے ناپسندیدگی رکھتے ہیں؟ انہوں نے کہا: ہاں! مجھے وحشت کیسے ہو، جبکہ اللہ فرماتا ہے: میں اس کا ہم نشین ہوں جو مجھے یاد کرے۔ ہم اس نقل کی سند پر حکم نہیں لکھتے۔',[4]),
 P('عبد القدوس بن بکر نے محمد بن نضر سے روایت کیا کہ انہوں نے کہا: علم کا آغاز سننا اور خاموش رہنا ہے، پھر اسے یاد کرنا، پھر اس پر عمل کرنا، پھر اسے پھیلانا۔ ہم اس نقل کی سند پر حکم نہیں لکھتے۔',[5]),
 P('ابن مبارک نے کہا: محمد بن نضر جب موت کا ذکر کرتے تو ان کے جوڑ کانپنے لگتے۔',[6]),
 P('ابو الاحوص نے کہا: محمد بن نضر نے اپنے اوپر قسم لازم کر لی تھی کہ صرف اسی وقت سوئیں گے جب آنکھ ان پر غالب آ جائے۔',[7]))
out=[{'replace':638,'ur':'محمد بن نضر حارثی کوفی رحمہ اللہ','ar':'محمد بن النضر الحارثي الكوفي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]

json.dump(out,open("tools/salaf/bio/588_nadr.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
print(sum(len(p["p"]) for p in parts),"paragraphs",PG[0],PG[-1])
