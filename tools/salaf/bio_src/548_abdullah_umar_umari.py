#!/usr/bin/env python3
"""Writes tools/salaf/bio/548_abdullah_umar_umari.json (Siyar row 1351)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1394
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
 P('عبداللہ بن عمر بن حفص بن عاصم عدوی، امیر المومنین سیدنا عمر بن خطاب رضی اللہ عنہ کی اولاد میں سے، قرشی، عدوی، عمری، مدنی، کنیت ابو عبدالرحمن۔ امام ذہبی نے انہیں محدث، امام اور صدوق لکھا ہے۔ وہ مدینہ کے عالم عبیداللہ بن عمر کے بھائی ہیں، اور ان کے دو اور بھائی عاصم اور ابو بکر ہیں۔',[0]),
 P('ان کی پیدائش سہل بن سعد اور انس بن مالک رضی اللہ عنہما کے زمانے میں ہوئی۔ انہوں نے نافع عمری، سعید مقبری، وہب بن کیسان، زہری، ابو زبیر، اپنے بھائی عبیداللہ بن عمر اور ایک جماعت سے حدیث بیان کی۔ ان سے وکیع، ابن وہب، سعید بن ابی مریم، قعنبی، اسحاق بن محمد فروی، ابو جعفر نفیلی، ابو نعیم، عبدالعزیز اویسی، ابو مصعب زہری اور بہت سے لوگوں نے روایت کی۔',[1,2,3]),
 P('امام ذہبی نے لکھا: وہ عالم، عامل بالعلم، نیک اور حسن الحدیث تھے۔ امام احمد نے فرمایا: وہ نیک آدمی تھے، اپنے بھائی کی زندگی میں ان سے حدیث کے بارے میں پوچھا جاتا تو کہتے: جب تک ابو عثمان (عبیداللہ) زندہ ہیں تو نہیں۔',[4,9]))
part('اہل علم کے اقوال',
 P('امام احمد بن حنبل نے کہا: ان میں حرج نہیں؛ اور ایک دوسرے موقع پر کہا: وہ اسانید میں اضافہ کر دیتے اور (ثقات کی) مخالفت کرتے تھے۔ یحییٰ بن معین نے کہا: «صویلح»۔ یحییٰ قطان ان سے روایت نہیں کرتے تھے جب کہ عبدالرحمن بن مہدی روایت کرتے تھے۔ ابن مدینی نے کہا: ضعیف ہیں۔ نسائی نے کہا: قوی نہیں۔',[5,6,7,8,10,11]),
 P('ابن حبان نے ان کی کئی مرفوع روایات ذکر کیں، مثلاً نافع عن ابن عمر سے (ایک روایت) کہ جو کسی کاہن کے پاس آیا… ؛ اور یہ کہ نبی صلی اللہ علیہ وسلم وضو کرتے تو داڑھی کا خلال فرماتے؛ اور یہ کہ اہل قباء جمعہ ادا کرتے تھے؛ اور یہ کہ حرام حلال کو حرام نہیں کرتا۔ ابن عدی نے کہا: مجھے امید ہے کہ ان میں حرج نہیں۔',[12,13,14,15,16]),
 P('امام ذہبی نے لکھا: ان کی حدیث میں ناقد متردد رہتا ہے؛ ہاں اگر کوئی شیخ ان کی روایت میں ان کی متابعت کر دے تو وہ حسن قوی ہے، ان شاء اللہ۔',[18]))
part('وفات',
 P('امام ذہبی نے کہا: صحیح قول کے مطابق ان کی وفات 171 ہجری میں ہوئی۔',[17]))
out=[{'replace':598,'ur':'عبداللہ بن عمر بن حفص عمری رحمہ اللہ','ar':'عبد الله بن عمر بن حفص العمري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/548_abdullah_umar_umari.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
