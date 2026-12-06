#!/usr/bin/env python3
"""Writes tools/salaf/bio/549_fath_mawsili.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1399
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
 P('فتح بن محمد بن وشاح ازدی موصلی؛ امام ذہبی نے انہیں اپنے زمانے کا زاہد اور اولیاء میں سے ایک لکھا ہے۔ انہوں نے عطاء بن ابی رباح سے روایت کی، اور ان سے معافی بن عمران اور محمد بن عبدالرحمن طفاوی وغیرہ نے روایت کی۔ وہ فتح موصلی کبیر ہیں۔',[0,1,2,12]),
 P('امام ذہبی نے لکھا کہ ان کے کئی احوال و مقامات تھے اور تقویٰ میں مضبوط قدم رکھتے تھے۔',[3]))
part('ان کے احوال',
 P('معافی بن عمران نے کہا: میں نے ان سے زیادہ عقل مند کوئی نہیں دیکھا۔ معافی نے انہیں ہزار (درہم) بھیجے تو انہوں نے لوٹا دیے اور صرف ایک درہم لیا، حالانکہ ان کے گھر والے محتاج تھے۔',[4,6]),
 P('کہا گیا کہ وہ مچھلی کا شکار کیا کرتے تھے، پھر بھٹی میں آگ جلانے لگے؛ ایک مچھلی نے انہیں جماعت (کی نماز) سے مشغول کر دیا تو انہوں نے اسے چھوڑ دیا۔ اور کہا گیا کہ وہ بیٹھے بیٹھے ہی سوتے تھے، بہت رونے والے، اللہ سے ڈرنے والے اور تہجد گزار تھے۔ ہم ان باتوں کی سند پر حکم نہیں لکھتے۔',[5,7]),
 P('کہا گیا کہ موصل کا والی ان کے پاس آیا تو ان کا بیٹا باہر نکلا اور کہا کہ وہ سو رہے ہیں۔ انہوں نے پکار کر کہا: میں سو نہیں رہا، میرا اور تمہارا کیا تعلق؟ والی نے کہا: یہ دس ہزار ہیں، انہیں لے لیں؛ تو انہوں نے انکار کر دیا۔ ہم اس کی سند پر بھی حکم نہیں لکھتے۔',[8,9]))
part('وفات',
 P('امام ذہبی نے کہا: ان کی وفات 170 ہجری میں ہوئی؛ اور کہا گیا کہ 165 ہجری میں۔ ہم ان میں سے کسی کو ترجیح نہیں دیتے۔',[10,11]))
out=[{'replace':599,'ur':'فتح بن محمد موصلی کبیر رحمہ اللہ','ar':'الفتح بن محمد الموصلي الكبير رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/549_fath_mawsili.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
