#!/usr/bin/env python3
"""Writes tools/salaf/bio/482_abdulhamid_jafar.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1275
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
 P('عبدالحمید بن جعفر بن عبداللہ بن حکم بن رافع انصاری مدنی، ابو سعد رحمہ اللہ۔ امام ذہبی نے انہیں امام، محدث اور ثقہ لکھا ہے؛ وہ مدینہ کے فقہاء میں سے تھے۔',[0,5]),
 P('انہوں نے اپنے والد، نافع، محمد بن عمر بن عطاء، سعید مقبری، اپنے والد کے چچا عمر بن حکم، یزید بن ابی حبیب اور ایک جماعت سے روایت کی؛ ان سے یحییٰ قطان، ابن وہب، ابو اسامہ، ابو عاصم، واقدی، بکر بن بکار اور دیگر نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل اور نسائی نے کہا: ان میں کوئی حرج نہیں۔ ابن معین نے کہا: وہ ثقہ تھے، ان پر قدر کا الزام لگایا جاتا ہے۔ ابن مدینی نے یحییٰ (قطان) سے نقل کیا: سفیان ثوری عبدالحمید پر حملہ کرتے تھے، میں نے ان سے بات کی تو یحییٰ نے کہا: مجھے نہیں معلوم ان کا اور ان کا کیا معاملہ ہے۔ عباس نے ابن معین سے نقل کیا کہ یحییٰ بن سعید (قطان) عبدالحمید کو ضعیف کہتے تھے مگر ان سے روایت بھی کی ہے۔',[3,4,6,7]),
 P('سفیان ثوری کو ان سے اس بات پر ناگواری تھی کہ وہ محمد بن عبداللہ بن حسن (نفس زکیہ) کے ساتھ نکلے تھے۔ امام ذہبی نے کہا: قدر کے الزام سے ایک جماعت آلودہ کی گئی اور ان کی حدیث صحیحین یا ان میں سے ایک میں ہے، کیونکہ وہ صدق اور اتقان سے موصوف ہیں۔ انہوں نے کہا: جماعت نے ان سے دلیل لی سوائے بخاری کے، اور وہ حسن الحدیث ہیں۔',[5,8,10]))
part('وفات',
 P('ان کی وفات 153 ہجری میں ہوئی۔',[9]))
out=[{'replace':532,'ur':'عبد الحمید بن جعفر انصاری رحمہ اللہ','ar':'عبد الحميد بن جعفر الأنصاري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (7/16–17)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/482_abdulhamid_jafar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
