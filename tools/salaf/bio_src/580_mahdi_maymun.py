#!/usr/bin/env python3
"""Writes tools/salaf/bio/580_mahdi_maymun.json (Siyar row 1413)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=None
def locate7(S,n=40,V=8):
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
S=PG=None
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 8/%s}}'%(a if a==b else '%d–%d'%(a,b))
def P(t,sg): return t.rstrip()+fn(sg)
def FS(v,pg): return '{{الطبقات الکبریٰ، امام ابن سعد، %d/%s}}'%(v,pg)
def PS(t,v,pg): return t.rstrip()+FS(v,pg)
def run(rownum,sec,ur,ar,fname,plan):
    global S,PG,parts
    S=segs(row(rownum));PG=locate7(S,40);parts=[]
    for h,*ps in plan: parts.append({'h':h,'p':[P(t,sg) for t,sg in ps]})
    out=[{'replace':sec,'ur':ur,'ar':ar,'arabic':{'book':'sh10906','row':rownum,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
    json.dump(out,open('tools/salaf/bio/'+fname,'w',encoding='utf8'),ensure_ascii=False,indent=1);print('ok',fname,PG[0],PG[-1])
run(1443,630,'مہدی بن میمون ازدی رحمہ اللہ','مهدي بن ميمون الأزدي رحمه الله (ت ١٧٢هـ)','580_mahdi_maymun.json',[
 ('تعارف',
  ('مہدی بن میمون، کنیت ابو یحییٰ، کردی، ازدی، پھر معولی (آزاد کردہ)، بصری۔ امام ذہبی نے انہیں امام، حافظ، ثقہ اور طویل عمر پانے والے ثبت راویوں میں سے ایک لکھا ہے، اور وہ صحاح ستہ کے راوی ہیں۔',[0]),
  ('انہوں نے ابو رجاء عطاردی، محمد بن سیرین، حسن بصری، غیلان بن جریر، ابو الوازع جابر بن عمرو راسبی، واصل احدب اور واصل مولیٰ ابی عیینہ سمیت کئی لوگوں سے روایت کی۔ انہوں نے قرآن شعیب بن حبحاب پر پڑھا، اور یعقوب حضرمی نے ان کے سامنے ختم قرآن پیش کیا، اس لیے وہ قراءات میں ان کے بڑے مشایخ میں سے تھے۔',[1,2]),
  ('ان سے یحییٰ قطان، ابن مہدی، عارم، ابو الولید، مسدد، موسیٰ بن اسماعیل، ہدبہ، عبداللہ بن محمد بن اسماء، عبداللہ بن معاویہ جمحی اور دوسروں نے روایت کی؛ اور ان کے ساتھیوں میں سے ہشام بن حسان نے بھی ان سے روایت کی۔',[3,4])),
 ('اہل علم کی رائے اور وفات',
  ('شعبہ اور امام احمد بن حنبل نے انہیں ثقہ کہا۔ ابن سعد نے کہا: وہ کردی تھے اور 172 ہجری میں فوت ہوئے۔',[5,6]))])
