#!/usr/bin/env python3
"""Writes tools/salaf/bio/495_abubakr_maryam.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1296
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
 P('ابو بکر بن عبداللہ بن ابی مریم غسانی حمصی رحمہ اللہ، امام ذہبی کے الفاظ میں: امام، محدث، قدوہ، ربانی، اہل حمص کے شیخ۔ ابو الیمان نے کہا: ان کا نام بکر ہے؛ امام ذہبی نے لکھا کہ ظاہر یہی ہے کہ ان کا نام ہی ان کی کنیت ہے۔',[0, 4]),
 P('ان کی ولادت عبدالملک کے دور میں اور سیدنا ابو امامہ رضی اللہ عنہ کی زندگی میں ہوئی۔ انہوں نے خالد بن معدان، راشد بن سعد، بلال بن ابی الدرداء، مکحول، ابو راشد حبرانی، ضمرہ بن حبیب، حکیم بن عمیر، حبیب بن عبید، محمد بن زیاد اور بہت سوں سے روایت کی؛ ان سے اسماعیل بن عیاش، بقیہ، ابن مبارک، ولید، ابو الیمان، علی بن عیاش، ابو مغیرہ اور دوسروں نے روایت کی۔',[1, 2, 3]))
part('عبادت',
 P('یزید بن ہارون نے کہا: وہ محنت کرنے والے عبادت گزاروں میں سے تھے۔ بقیہ نے کہا: ابو بکر بن ابی مریم کی بستی - جس میں زیتون بہت ہے - کے ایک شخص نے ہم سے کہا: اس بستی میں کوئی درخت نہیں مگر ابو بکر پوری رات اس کے پاس نماز کے لیے کھڑے رہے۔ ایک قول ہے کہ ان کے رخساروں پر آنسوؤں کا نشان تھا۔',[9, 10, 11]))
part('ائمہ کا کلام',
 P('احمد بن حنبل وغیرہ نے ان کے حفظ کی وجہ سے انہیں ضعیف کہا۔ ابو اسحاق جوزجانی نے کہا: وہ متماسک ہیں۔ ابن عدی نے کہا: ان کی حدیثیں صالح ہیں مگر ان سے دلیل نہیں لی جاتی۔ ابن حبان نے کہا: وہ برے حافظے کے تھے، کسی چیز کی روایت کرتے تو وہم میں پڑ جاتے اور فاحش غلطی کرتے، یہاں تک کہ ترک کیے جانے کے مستحق ہوئے۔ امام ذہبی نے کہا: ان کی حدیث حسن کے درجے کو نہیں پہنچتی۔',[5, 6, 7, 8, 13]))
part('وفات',
 P('یزید بن عبد ربہ نے کہا: ان کی وفات 156 ہجری میں ہوئی۔',[12]))
out=[{'replace':545,'ur':'ابو بکر بن ابی مریم غسانی رحمہ اللہ','ar':'أبو بكر بن أبي مريم الغساني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/495_abubakr_maryam.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
