#!/usr/bin/env python3
"""Writes tools/salaf/bio/492_hisham_ghaz.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1292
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
 P('ہشام بن غاز بن ربیعہ جرشی دمشقی رحمہ اللہ۔ امام ذہبی نے انہیں امام، مقرئ اور محدث لکھا ہے؛ ان کی کنیت ابو العباس، اور کہا گیا: ابو ربیعہ، اور کہا گیا: ابو عبداللہ۔',[0, 1, 2]),
 P('انہوں نے سیدنا انس بن مالک رضی اللہ عنہ سے روایت کی - اگر یہ درست ہو - اور عطاء بن ابی رباح، عمرو بن شعیب، مکحول، عبادہ بن نسی، زہری، نافع اور ایک جماعت سے؛ اور یحییٰ ذماری کے سامنے قرآن پڑھا۔ ان سے ان کے بیٹے عبدالوہاب، ابن مبارک، وکیع، ولید، عیسیٰ بن یونس، شبابہ، اسحاق بن سلیمان رازی اور دوسروں نے روایت کی۔',[3, 4, 5, 6]),
 P('ابو مسہر نے کہا: ہشام بن غاز ابو جعفر (منصور) کے بیت المال پر تھے۔',[11]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل نے کہا: حدیث میں صالح ہیں۔ یحییٰ بن معین سے عباس نے نقل کیا: ان میں کوئی حرج نہیں۔ محمد بن عبداللہ بن عمار نے کہا: شامی، ثقہ۔ ابن خراش نے کہا: بہترین لوگوں میں سے تھے۔ فسوی نے دحیم سے پوچھا تو انہوں نے کہا: حدیث میں ان کی استقامت کتنی اچھی ہے!',[7, 8, 9, 10, 11]))
part('وفات',
 P('کہا جاتا ہے کہ ان کی وفات 156 ہجری میں ہوئی، اور یحییٰ بن معین نے کہا: 153 ہجری میں۔ ہم ان میں سے کسی ایک کو ترجیح نہیں دیتے۔',[12, 13]))
out=[{'replace':542,'ur':'ہشام بن غاز جرشی رحمہ اللہ','ar':'هشام بن الغاز الجرشي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/492_hisham_ghaz.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
