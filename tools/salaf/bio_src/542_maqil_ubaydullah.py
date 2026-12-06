#!/usr/bin/env python3
"""Writes tools/salaf/bio/542_maqil_ubaydullah.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1378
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
 P('معقل بن عبیداللہ جزری، کنیت ابو عبداللہ، بنو عبس کے آزاد کردہ غلام؛ امام ذہبی نے انہیں محدث اور امام لکھا ہے۔ انہوں نے عطاء بن ابی رباح، عمرو بن شعیب، میمون بن مہران، نافع، زہری، ابو زبیر مکی، زید بن ابی انیسہ اور کئی دوسروں سے حدیث بیان کی۔',[0,1]),
 P('ان سے ابو نعیم، فریابی، حسن بن محمد بن اعین، سعید بن حفص نفیلی، ابو جعفر نفیلی اور دوسرے لوگوں نے روایت کی۔',[2]))
part('اہل علم کے اقوال',
 P('یحییٰ بن معین کا قول ان کے بارے میں مختلف رہا؛ معاویہ بن صالح نے ان سے «ضعیف» نقل کیا۔ امام مسلم نے ان سے حجت پکڑی۔ امام احمد نے کہا: صالح الحدیث ہیں۔ نسائی نے کہا: ان میں حرج نہیں۔',[3,4,5,6,7]),
 P('امام ذہبی نے کہا: مجھے ان کی کوئی منکر روایت معلوم نہیں کہ اسے ذکر کروں، اور ان کی حدیث حسن کے درجے سے نیچے نہیں آتی، واللہ الموفق۔',[9]))
part('وفات',
 P('ابو عوانہ نے (یا کسی اور نے) ذکر کیا کہ ان کی وفات 166 ہجری میں ہوئی۔',[8]))
out=[{'replace':592,'ur':'معقل بن عبید اللہ جزری رحمہ اللہ','ar':'معقل بن عبيد الله الجزري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/542_maqil_ubaydullah.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
