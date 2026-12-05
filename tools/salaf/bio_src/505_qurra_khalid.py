#!/usr/bin/env python3
"""Writes tools/salaf/bio/505_qurra_khalid.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1312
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
 P('قرہ بن خالد سدوسی بصری، ابو خالد - اور کہا گیا: ابو محمد - رحمہ اللہ۔ امام ذہبی نے انہیں حافظ اور حجت لکھا ہے۔',[0]),
 P('انہوں نے محمد بن سیرین، حسن، یزید بن عبداللہ بن شخیر، ابو رجاء عطاردی، معاویہ بن قرہ، حمید بن ہلال، سیار ابو الحکم، عمرو بن دینار، قتادہ، ضحاک اور کئی دوسروں سے روایت کی۔ ان سے پرانے لوگوں میں شعبہ بن حجاج نے روایت کی، اور یحییٰ قطان، بشر بن مفضل، ابن مہدی، معاذ بن معاذ، خالد بن حارث، ابو عامر عقدی، ابو عاصم، مسلم بن ابراہیم، ابو نعیم اور بہت سوں نے۔ علی بن مدینی نے کہا کہ ان کی تقریباً سو حدیثیں ہیں۔',[1, 2, 3, 4]))
part('ائمہ کے اقوال',
 P('یحییٰ بن سعید قطان نے کہا: قرہ ہمارے پاس ہمارے مشائخ میں سب سے مضبوط تھے۔ احمد بن حنبل سے ان کے اور عمران بن حدیر کے بارے میں پوچھا گیا تو کہا: ان میں سے ہر ایک ثقہ ہے۔ یحییٰ بن معین نے ثقہ کہا۔ ابو حاتم نے کہا: قرہ مجھے جریر بن حازم سے زیادہ پسند ہیں، قرہ میرے نزدیک ثبت ہیں۔ ابو مسعود رازی سے پوچھا گیا کہ قرہ زیادہ مضبوط ہیں یا حسین معلم؟ کہا: قرہ زیادہ مضبوط ہیں۔ ابو داود نے ان کی شان بلند کی؛ نسائی نے کہا: ثقہ۔',[5, 6, 7, 8, 9, 10, 11]))
part('وفات',
 P('کہا گیا کہ قرہ کی وفات 154 ہجری میں ہوئی۔',[12]))
out=[{'replace':555,'ur':'قرہ بن خالد سدوسی رحمہ اللہ','ar':'قرة بن خالد السدوسي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/505_qurra_khalid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
