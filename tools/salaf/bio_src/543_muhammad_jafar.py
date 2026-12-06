#!/usr/bin/env python3
"""Writes tools/salaf/bio/543_muhammad_jafar.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1380
def locate7(S,n=40,V=7):
    P=[p for p in load() if p[0]==V];cur=None
    for nn in (n,30,25):
        k0=NN(S[0])[:nn]
        for i,p in enumerate(P):
            if k0 in p[2]: cur=i;break
        if cur is not None: break
    out=[]
    for s in S:
        k=NN(s)[:n];f=None
        for i in range(cur,min(cur+60,len(P))):
            if k in P[i][2]: f=i;break
        if f is None: f=cur
        cur=f;out.append((P[f][0],P[f][1]))
    return out
S=segs(row(R));PG=locate7(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 7/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
N='ہم اس سند پر حکم نہیں لکھتے۔'
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
part('تعارف',
 P('محمد بن جعفر بن ابی کثیر انصاری، ان کے آزاد کردہ غلام، مدنی؛ امام ذہبی نے انہیں حافظ لکھا ہے۔ وہ اسماعیل بن جعفر، کثیر بن جعفر، یحییٰ بن جعفر اور یعقوب بن جعفر کے بھائی ہیں؛ ان سب میں مشہور محمد اور اسماعیل ہیں۔',[0]),
 P('انہوں نے ابو طوالہ عبداللہ بن عبدالرحمن، زید بن اسلم، شریک بن ابی نمر، ہشام بن عروہ، یحییٰ بن سعید اور کئی دوسروں سے روایت کی۔ ان سے خالد بن مخلد، سعید بن ابی مریم، عیسیٰ بن مینا قالون، عبدالعزیز بن عبداللہ اویسی، اسحاق بن محمد فروی اور دوسروں نے حدیث بیان کی۔',[1,2]))
part('اہل علم کے اقوال',
 P('یحییٰ بن معین وغیرہ نے انہیں ثقہ کہا۔ امام ذہبی نے لکھا: ان کی حدیث ہمیں عالی سند کے ساتھ نہیں ملی، سوائے اس طرز کے جو صحیح بخاری میں ہے۔',[3,5]))
part('وفات',
 P('امام ذہبی نے کہا: وہ سلیمان بن بلال کے ساتھ تقریباً 170 ہجری میں فوت ہوئے، ساٹھ سال کے لگ بھگ عمر میں، اور وہ ابن علیہ اور انس بن عیاض کے طبقے سے ہیں؛ انہیں اپنے ہم عصروں سے پہلے یہاں اس لیے ذکر کیا کہ ان کی وفات پہلے ہوئی، واللہ اعلم۔',[4]))
out=[{'replace':593,'ur':'محمد بن جعفر بن ابی کثیر انصاری رحمہ اللہ','ar':'محمد بن جعفر بن أبي كثير الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/543_muhammad_jafar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
