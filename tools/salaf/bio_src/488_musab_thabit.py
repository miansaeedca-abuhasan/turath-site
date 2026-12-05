#!/usr/bin/env python3
"""Writes tools/salaf/bio/488_musab_thabit.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1284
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
 P('مصعب بن ثابت بن عبداللہ بن زبیر بن عوام اسدی زبیری مدنی، ابو عبداللہ رحمہ اللہ۔ امام ذہبی نے انہیں قدوہ اور امام لکھا ہے۔ انہوں نے اپنے والد، عطاء بن ابی رباح، نافع عمری اور محمد بن منکدر سے روایت کی؛ ان سے ان کے بیٹے عبداللہ (والی یمن)، حاتم بن اسماعیل، عبدالعزیز دراوردی، واقدی، عبدالرزاق اور ایک جماعت نے روایت کی۔',[0,1,2]),
 P('ان کے پوتے زبیر بن بکار نے ’’نسب‘‘ میں لکھا: ان کی والدہ کلبیہ تھیں جنہیں ان کے والد نے سکینہ بنت حسین سے سو اونٹنیوں کے عوض خریدا تھا۔ ' + N,[3]))
part('عبادت',
 P('زبیر بن بکار نے اپنے چچا مصعب سے نقل کیا: ان کے دادا اپنے زمانے کے سب سے بڑے عبادت گزاروں میں سے تھے، اور وہ اور ان کے بھائی نافع نے اپنی عمر کے پچاس سال روزے رکھے۔ یحییٰ بن مسکین نے کہا: میں نے مصعب بن ثابت سے زیادہ نماز پڑھنے والا کوئی نہیں دیکھا، وہ ہر دن رات میں ہزار رکعت پڑھتے اور ہمیشہ روزہ رکھتے۔ ان کی بیٹی اسماء بنت مصعب نے بھی یہی بیان کیا؛ مصعب بن عثمان اور خالد بن وضاح نے کہا کہ وہ عبادت سے سوکھ گئے تھے اور اپنے زمانے کے سب سے فصیح لوگوں میں سے تھے۔ ' + N,[4,5,6,7]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل نے کہا: ضعیف ہیں۔ نسائی وغیرہ نے کہا: قوی نہیں۔ ابو حاتم نے کہا: ان سے دلیل نہیں لی جاتی۔ ابن معین سے منقول ہے: کچھ نہیں۔ ابن حبان نے کہا: منکر الحدیث ہیں، اس لیے ان کی حدیث سے بچنا چاہیے۔ دراوردی نے ان سے، انہوں نے عبداللہ بن ابی طلحہ سے، انہوں نے سیدنا انس رضی اللہ عنہ سے مرفوعاً روایت کیا: ’’بہترین مجلسیں وہ ہیں جو سب سے کشادہ ہوں‘‘۔ ' + N,[8,9,10,11,12,13]))
part('وفات',
 P('ابن حبان نے کہا: ان کی وفات 157 ہجری میں ہوئی اور ان کی عمر تہتر سال تھی۔',[14]))
out=[{'replace':538,'ur':'مصعب بن ثابت بن عبداللہ بن زبیر رحمہ اللہ','ar':'مصعب بن ثابت بن عبد الله بن الزبير رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (7/23–25)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/488_musab_thabit.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
