#!/usr/bin/env python3
"""Writes tools/salaf/bio/494_utba_ghulam.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1294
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
 P('عتبہ غلام بن ابان بصری رحمہ اللہ، زاہد، خشوع والے اور خوف زدہ؛ اپنے غم میں حسن بصری سے مشابہ سمجھے جاتے تھے۔ سلمہ فراء نے کہا: وہ بصرہ کے عبادت گزاروں میں سے تھے، ہمیشہ روزہ رکھتے اور ساحلوں اور قبرستان میں رہتے۔',[0, 1, 6]))
part('زہد اور کسب',
 P('ابو عمر بصری نے کہا: عتبہ کی کل پونجی ایک پیسہ تھی جس سے وہ چٹائی کے پتے خریدتے، انہیں بنتے اور تین پیسوں میں بیچتے؛ ایک پیسہ صدقہ کرتے، ایک سے رات کا کھانا کھاتے، اور ایک پیسہ پونجی رہتا۔ ایک قول ہے کہ ان کا نفس گوشت مانگتا تھا تو انہوں نے سات سال اسے ٹالے رکھا۔ ان سے منقول ہے: مجھے وہ شخص پسند نہیں جو کوئی پیشہ نہ اپنائے۔',[7, 8, 9]),
 P('ان کے اقوال: جو شخص اللہ کو پہچان لے وہ اس سے محبت کرتا ہے، اور جو اس سے محبت کرے وہ اس کی اطاعت کرتا ہے۔ اور: میں تو اپنی کوتاہی پر روتا ہوں۔ مخلد بن حسین نے عتبہ اور ان کے ساتھی یحییٰ واسطی کا ذکر کر کے کہا: گویا انبیاء نے ان کی تربیت کی ہے۔',[10, 11, 12]))
part('عبادت کی ایک رات اور شہادت',
 P('ریاح قیسی نے کہا: وہ میرے پاس رات رہے تو میں نے انہیں سجدے میں کہتے سنا: اے اللہ! عتبہ کو پرندوں کے پوٹوں اور درندوں کے پیٹوں سے اکٹھا کرنا۔',[2]),
 P('مخلد بن حسین نے کہا: عتبہ غلام جہاد کے لیے ہمارے پاس آئے اور کہا: میں نے خواب میں دیکھا کہ میں مصیصہ آتا ہوں اور جہاد کرتا ہوں اور شہید ہوتا ہوں۔ ایک شخص نے انہیں اپنا گھوڑا اور ہتھیار دیا اور کہا: میں بیمار ہوں، میری طرف سے جہاد کرو۔ رومیوں سے مڈبھیڑ ہوئی تو سب سے پہلے شہید ہونے والے وہی تھے۔',[3, 4, 5]),
 P('ایک قول ہے کہ جب وہ جہاد کو نکلے تو کہا: میرا گھر نہ کھولنا؛ جب وہ شہید ہوئے تو گھر کھولا گیا، اس میں کھودی ہوئی قبر اور لوہے کا طوق ملا۔ مسلم بن ابراہیم نے کہا: میں نے عتبہ کو دیکھا، اور کہا جاتا تھا کہ پرندے ان کی بات مانتے ہیں۔ یہ باتیں بغیر سند کے نقل ہوئی ہیں، ہم ان پر حکم نہیں لگاتے۔',[13, 14, 15]))
out=[{'replace':544,'ur':'عتبہ غلام بن ابان بصری رحمہ اللہ','ar':'عتبة الغلام بن أبان البصري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/494_utba_ghulam.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
