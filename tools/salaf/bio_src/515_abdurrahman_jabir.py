#!/usr/bin/env python3
"""Writes tools/salaf/bio/515_abdurrahman_jabir.json (Siyar row 1328)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1328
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
 P('عبدالرحمن بن یزید بن جابر ازدی رحمہ اللہ۔ امام ذہبی نے انہیں امام، حافظ اور اوزاعی کے ساتھ شام کا فقیہ لکھا ہے۔ ان کی کنیت ابو عتبہ ہے؛ ازدی، دمشقی اور دارانی کہلاتے ہیں۔',[0]),
 P('وہ عبدالملک بن مروان کی خلافت میں پیدا ہوئے، انہوں نے بڑے لوگوں کو دیکھا، اور امام ذہبی کے خیال میں بعض صحابہ کو بھی دیکھا۔ (یہ امام ذہبی کا اپنا گمان ہے، «فیما أرى» کے الفاظ کے ساتھ۔)',[1]),
 P('انہوں نے ابو سلام اسود، ابو اشعث صنعانی، مکحول، عبداللہ بن عامر یحصبی، ابن شہاب زہری، ابو کبشہ سلولی، عطیہ بن قیس اور بہت سے دوسروں سے روایت کی۔',[2]),
 P('ان سے ان کے بیٹے عبداللہ، ولید بن مسلم، ابن مبارک، عمر بن عبدالواحد، محمد بن شابور، ایوب بن سوید، حسین جعفی اور بہت سے دوسرے لوگوں نے روایت کی۔',[3]))
part('اہل علم کے اقوال',
 P('یحییٰ بن معین اور ابو حاتم نے انہیں ثقہ قرار دیا۔ احمد بن حنبل نے کہا: ابن جابر میں کوئی حرج نہیں۔',[4,8]),
 P('ابو مسہر نے انہیں پایا اور دیکھا، لیکن ان سے سنا نہیں۔ امام ذہبی نے لکھا: ہمیں یہ بات پہنچی کہ منصور نے انہیں بغداد بلوایا تو وہ اس کے پاس گئے۔',[5]),
 P('ولید بن مسلم نے ابن جابر سے روایت کیا: میں اپنے والد کے پیچھے سوار ہوا کرتا تھا ولید (بن عبدالملک) کے زمانے میں، تو ہمارے پاس سلیمان بن یسار آئے، میرے والد نے انہیں حمام کی دعوت دی اور ان کے لیے کھانا بنایا؛ اور میں ہشام بن عبدالملک کے زمانے میں تقسیم کی جگہوں پر جایا کرتا تھا۔ ' + N,[6]),
 P('صدقہ بن خالد نے ابن جابر سے روایت کیا: خالد بن لجلاج نے مکحول سے کہا: اس سے پوچھو، جو ہوا اس کے بارے میں بھی اور جو نہیں ہوا اس کے بارے میں بھی، یعنی ابن جابر سے۔ ' + N,[7]))
part('ان کی نصیحت',
 P('ولید بن مسلم نے کہا: میں نے عبدالرحمن بن یزید بن جابر کو کہتے سنا: علم صرف اسی سے لکھو جو طلب حدیث میں پہچانا جاتا ہو۔',[9]))
part('وفات',
 P('ابو عبید اور خلیفہ بن خیاط نے کہا: وہ 153 ہجری میں فوت ہوئے۔ ابو مسہر اور ایک جماعت نے کہا: 154 ہجری میں۔ ہم ان میں سے کسی کو ترجیح نہیں دیتے۔',[10,11]))
out=[{'replace':565,'ur':'عبدالرحمن بن یزید بن جابر ازدی رحمہ اللہ','ar':'عبد الرحمن بن يزيد بن جابر الأزدي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/515_abdurrahman_jabir.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
