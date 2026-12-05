#!/usr/bin/env python3
"""Writes tools/salaf/bio/524_wuhayb.json (Siyar row 1346)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1346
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
 P('وہیب بن ورد مکی رحمہ اللہ۔ امام ذہبی نے انہیں عابد اور ربانی لکھا ہے؛ ان کی کنیت ابو امیہ ہے، اور کہا جاتا ہے کہ ابو عثمان مکی، بنو مخزوم کے آزاد کردہ غلام؛ اور ان کا نام عبدالوہاب بتایا جاتا ہے۔ وہ عبدالجبار بن ورد کے بھائی ہیں۔',[0,1,2]),
 P('انہوں نے ایک ایسے تابعی سے روایت کی جس کی سیدہ عائشہ رضی اللہ عنہا سے ملاقات ہوئی تھی، نیز حمید اعرج اور عمر بن محمد بن منکدر سے۔',[3,4]),
 P('ان سے بشر بن منصور سلمی، ابن مبارک، عبدالرزاق، ادریس بن محمد روذی اور دوسرے لوگوں نے روایت کی۔',[5]))
part('عبادت اور ان کے اقوال',
 P('ابن ادریس نے کہا: میں نے ان سے بڑھ کر عبادت گزار نہیں دیکھا۔ ابن مبارک نے بیان کیا کہ وہیب سے پوچھا گیا: کیا گناہ کرنے والا عبادت کا مزہ پاتا ہے؟ کہا: نہیں، بلکہ وہ بھی نہیں جو گناہ کا ارادہ کرے۔',[6,7]),
 P('ثوری سے روایت ہے کہ انہوں نے کہا: طبیب کے پاس چلو، یعنی وہیب کے پاس۔ اور کہا گیا ہے کہ انہوں نے قسم کھائی تھی کہ نہیں ہنسیں گے یہاں تک کہ فرشتے انہیں نزع کے وقت ان کے مقام کی خبر دیں۔ (یہ «قیل» کے صیغے سے ہے، سیر میں سند یا حکم نہیں۔)',[8,9]))
part('اہل علم کے اقوال',
 P('ابن معین نے کہا: ثقہ۔ نسائی نے کہا: ان میں کوئی حرج نہیں۔',[10,11]))
part('وفات',
 P('کہا گیا ہے کہ وہ 153 ہجری میں فوت ہوئے (سیر میں «قیل» کے الفاظ سے)۔',[12]))
out=[{'replace':574,'ur':'وہیب بن ورد مکی رحمہ اللہ','ar':'وهيب بن الورد المكي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/524_wuhayb.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
