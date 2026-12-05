#!/usr/bin/env python3
"""Writes tools/salaf/bio/520_harb_shaddad.json (Siyar row 1340)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1340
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
 P('حرب بن شداد یشکری رحمہ اللہ۔ امام ذہبی نے انہیں امام، ثقہ اور حافظ لکھا ہے؛ ان کی کنیت ابو خطاب ہے، یشکری اور بصری ہیں، اور ان کی روایات کتب ستہ میں ہیں۔',[0]),
 P('انہوں نے شہر بن حوشب، حسن بصری، یحییٰ بن ابی کثیر اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے عبدالرحمن بن مہدی، ابو داود، عمرو بن مرزوق، عبدالصمد بن عبدالوارث اور عبداللہ بن رجاء نے روایت کی۔',[2]))
part('اہل علم کے اقوال',
 P('احمد بن حنبل اور دوسرے علماء نے انہیں ثقہ کہا۔ فلاس نے کہا: یحییٰ بن سعید (قطان) ان سے روایت نہیں کرتے تھے۔ امام ذہبی نے اس پر لکھا: یہ راویوں کے بارے میں یحییٰ کی سخت گیری میں سے ہے، اور انہیں اپنے اجتہاد کا حق ہے، کیونکہ وہ راویوں کی جانچ میں حجت تھے۔',[4,5,6]))
part('وفات',
 P('حرب بن شداد 161 ہجری میں فوت ہوئے۔',[7]))
out=[{'replace':570,'ur':'حرب بن شداد یشکری رحمہ اللہ','ar':'حرب بن شداد اليشكري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/520_harb_shaddad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
