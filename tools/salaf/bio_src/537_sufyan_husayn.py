#!/usr/bin/env python3
"""Writes tools/salaf/bio/537_sufyan_husayn.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1366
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
 P('سفیان بن حسین بن حسن واسطی، کنیت ابو محمد؛ امام ذہبی نے انہیں حافظ اور صدوق لکھا ہے۔ انہوں نے حسن بصری، محمد بن سیرین، حکم بن عتیبہ، زہری اور ایاس بن معاویہ سے حدیث بیان کی۔',[0,1]),
 P('ان سے شعبہ، ہشیم، عباد بن عوام، یزید بن ہارون، عمر بن عبداللہ بن رزین اور ایک جماعت نے روایت کی۔',[2]))
part('اہل علم کے اقوال',
 P('امام ذہبی نے لکھا: ایک جماعت نے انہیں ثقہ کہا ہے، سوائے اس کے جو وہ زہری سے روایت کرتے ہیں، کیونکہ اس میں وہ اضطراب کا شکار ہوتے اور منکر باتیں لے آتے ہیں۔',[3]),
 P('عباس نے یحییٰ بن معین سے نقل کیا: ان میں حرج نہیں، لیکن وہ زہری کے بڑے شاگردوں میں سے نہیں ہیں۔ احمد بن ابی خیثمہ نے ابن معین سے نقل کیا: ثقہ ہیں، مہدی کو ادب سکھاتے تھے، صرف زہری سے ان کی روایت «لیس بذاک» ہے، کیونکہ انہوں نے ان سے صرف موسم حج میں سماع کیا تھا۔',[4,5]),
 P('ابو حاتم رازی نے کہا: ان کی حدیث صالح ہے لیکن ان سے حجت نہیں پکڑی جاتی، وہ محمد بن اسحاق کی طرح ہیں۔',[6]),
 P('ابن حبان نے کہا: ان کے معاملے میں انصاف یہ ہے کہ زہری سے ان کی روایت سے بچا جائے اور دوسروں سے ان کی روایت سے حجت پکڑی جائے، کیونکہ زہری کا صحیفہ ان پر خلط ملط ہو گیا تھا اور وہ اسے وہم کی بنیاد پر بیان کرتے تھے۔',[7]))
part('وفات',
 P('امام ذہبی نے کہا: ان کی وفات ابو جعفر (منصور) کی خلافت میں 150 ہجری کے چند سال بعد ہوئی، اور ان کی تقریباً تین سو احادیث ملتی ہیں۔',[8]))
out=[{'replace':587,'ur':'سفیان بن حسین واسطی رحمہ اللہ','ar':'سفيان بن حسين الواسطي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/537_sufyan_husayn.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
