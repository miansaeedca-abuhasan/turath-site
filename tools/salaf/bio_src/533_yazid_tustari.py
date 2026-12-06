#!/usr/bin/env python3
"""Writes tools/salaf/bio/533_yazid_tustari.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1361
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
 P('یزید بن ابراہیم تستری، کنیت ابو سعید، بصری، بنو تمیم کے آزاد کردہ غلام؛ امام ذہبی نے انہیں امام اور ثقہ لکھا ہے۔ امام ذہبی نے لکھا: میرے گمان میں ان کی پیدائش عبدالملک کی خلافت کے آخر میں ہوئی۔',[0,1]),
 P('انہوں نے محمد بن سیرین، حسن بصری، عطاء بن ابی رباح، ابن ابی ملیکہ، عمرو بن دینار، ابو زبیر، قتادہ، ایوب اور ایک جماعت سے حدیث بیان کی۔ ان سے ابن مبارک، وکیع، ابن مہدی، یزید بن ہارون، ابو داود، ابو اسامہ، ابو الولید، مسلم بن ابراہیم، عفان، ابو سلمہ تبوذکی، علی بن جعد، شیبان بن فروخ اور بہت سے لوگوں نے روایت کی۔',[2,3]))
part('اہل علم کے اقوال',
 P('امام احمد وغیرہ نے انہیں ثقہ کہا۔ یحییٰ بن معین نے کہا: وہ جریر بن حازم سے زیادہ پختہ ہیں اور ثقہ ہیں۔ ابو الولید نے کہا: وہ ہمارے نزدیک ہشام بن حسان سے زیادہ پختہ ہیں۔ وکیع نے دو بار کہا: ثقہ، ثقہ۔ ابو حاتم نے کہا: ثقہ ہیں، حسن بصری اور ابن سیرین کے درمیانے درجے کے شاگردوں میں سے ہیں۔',[4,5,6,7,8]),
 P('ابن سعد نے کہا: وہ ثقہ اور مضبوط تھے، عفان ان کے مرتبے کو بلند کرتے تھے، اور وہ بنو باہلہ میں رہتے تھے۔ علی بن مدینی نے کہا: وہ حسن بصری اور ابن سیرین کی روایات میں پختہ ہیں۔ ابو حاتم، ابو زرعہ اور نسائی وغیرہ نے بھی انہیں ثقہ کہا۔',[9,11,12]),
 P('ابن عدی نے کہا: میں نے ان کی وہ احادیث ناپسند کیں جو انہوں نے قتادہ عن انس سے روایت کیں، لیکن ان کی حدیث لکھی جاتی ہے، ان میں حرج نہیں اور امید ہے کہ وہ سچے ہیں۔ یحییٰ بن سعید قطان سے مروی ہے کہ انہوں نے قتادہ سے ان کی روایت کے بارے میں کہا: «لیس بذاک»۔',[10,13]))
part('وفات',
 P('ابو الولید نے کہا کہ ان کی وفات 161 ہجری میں ہوئی؛ فلاس نے کہا: 162 ہجری میں؛ اور ان کے پوتے ابو محمد بن سعید نے کہا: میرے دادا 163 ہجری میں فوت ہوئے۔ ہم ان میں سے کسی کو ترجیح نہیں دیتے۔',[14,15,16]))
part('امام حسن بصری رحمہ اللہ کا ایک فتویٰ',
 P('یزید بن ابراہیم کہتے ہیں کہ ہمیں حسن بصری نے بتایا: دادی وارث ہوتی ہے جب کہ اس کا بیٹا (میت کا باپ) زندہ ہو۔ (امام ذہبی نے یہ روایت اپنی سند سے ذکر کی ہے۔)',[18]))
out=[{'replace':583,'ur':'یزید بن ابراہیم تستری رحمہ اللہ','ar':'يزيد بن إبراهيم التستري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/533_yazid_tustari.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
