#!/usr/bin/env python3
"""Writes tools/salaf/bio/503_ibn_shawdhab.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1310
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
 P('عبداللہ بن شوذب بلخی، پھر بصری، ابو عبدالرحمن رحمہ اللہ، بیت المقدس میں مقیم۔ امام ذہبی نے انہیں امام اور عالم لکھا ہے۔ ابن عساکر نے کہا: وہ خراسانی ہیں، بصرہ میں رہے، پھر شام منتقل ہو کر بیت المقدس میں رہنے لگے۔',[0, 10]),
 P('انہوں نے حسن بصری، ابن سیرین، مکحول، مطر وراق، ابو تیاح اور ایک جماعت سے روایت کی؛ ان سے ابن مبارک، ضمرہ بن ربیعہ، ولید بن مزید عذری، ایوب بن سوید، محمد بن کثیر مصیصی اور کئی دوسروں نے روایت کی۔ ضمرہ نے بیان کیا کہ ان کی گزر بسر ان کے بازار میں کام کرنے والے غلاموں کی کمائی سے تھی۔',[1, 2, 6]))
part('اقوال اور تعریف',
 P('احمد بن حنبل وغیرہ نے انہیں ثقہ کہا، اور یحییٰ بن معین نے بھی ثقہ کہا۔ سفیان ثوری نے کہا: ابن شوذب ہمارے پاس رہے اور ہم انہیں اپنے ثقہ مشائخ میں شمار کرتے تھے۔ کثیر بن ولید نے کہا: جب میں ابن شوذب کو دیکھتا تو مجھے فرشتے یاد آ جاتے۔ انہوں نے مکحول سے سنا: وہ ذلیل ہوا جس کا کوئی بے وقوف نہ ہو۔',[3, 4, 5, 8, 9]))
part('ولادت اور وفات',
 P('وہ خود کہتے تھے: میری پیدائش 86 ہجری میں ہوئی۔ ضمرہ نے کہا: ان کی وفات 156 ہجری میں ہوئی۔ امام ذہبی نے لکھا کہ انہوں نے ستر سال عمر پائی۔',[7, 11, 12]))
out=[{'replace':553,'ur':'عبداللہ بن شوذب رحمہ اللہ','ar':'عبد الله بن شوذب رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/503_ibn_shawdhab.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
