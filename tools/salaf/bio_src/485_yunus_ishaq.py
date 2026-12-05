#!/usr/bin/env python3
"""Writes tools/salaf/bio/485_yunus_ishaq.json (Siyar row 1263)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate,load,N as NN
R=1281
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
 P('یونس بن ابی اسحاق عمرو بن عبداللہ ہمدانی سبیعی کوفی، ابو اسرائیل رحمہ اللہ۔ وہ کوفہ کے محدث، ان کے محدث (ابو اسحاق) کے بیٹے، دو حافظوں اسرائیل اور عیسیٰ کے والد، اسحاق کے بھائی اور یوسف بن اسحاق کے چچا تھے۔ امام ذہبی نے انہیں صادق علماء میں سے لکھا ہے اور وہ چھوٹے تابعین میں شمار ہوتے ہیں؛ وہ علم اور حفظ کے گھرانے سے تھے۔',[0,1,2,5]),
 P('انہوں نے سیدنا انس بن مالک رضی اللہ عنہ، ناجیہ بن کعب، شعبی، مجاہد، ابو بردہ اور ابو بکر (ابو موسیٰ اشعری کے دو بیٹوں)، ہلال بن خباب، اپنے والد ابو اسحاق اور ایک جماعت سے روایت کی؛ ان سے ان کے بیٹے عیسیٰ، ابن مبارک، یحییٰ قطان، وکیع، ابن مہدی، یحییٰ بن آدم، محمد بن یوسف فریابی، قبیصہ، علی بن محمد مدائنی اور بہت سے لوگوں نے روایت کی۔',[3,4]))
part('ائمہ کے اقوال',
 P('عبدالرحمن بن مہدی نے کہا: ان میں کوئی حرج نہیں۔ نسائی نے بھی یہی کہا۔ ابو حاتم نے کہا: سچے ہیں، ان سے دلیل نہیں لی جاتی۔ یحییٰ قطان نے کہا: ان میں غفلت تھی، اور یہ ان کی طبیعت میں تھی؛ وہ کہتے تھے: میرے والد نے مجھ سے بیان کیا، میں نے عدی بن حاتم سے سنا: ’’آگ سے بچو چاہے کھجور کے ایک ٹکڑے ہی کے ساتھ‘‘؛ پھر کہا: جبکہ سفیان اور شعبہ اسے ابو اسحاق سے، انہوں نے عبداللہ بن معقل سے، انہوں نے عدی بن حاتم سے روایت کرتے ہیں۔ احمد نے کہا: ان کی حدیث مضطرب ہے۔',[6,7,8,9,10,14,15]),
 P('سلم بن قتیبہ نے کہا: میں کوفہ سے آیا تو شعبہ نے پوچھا: کس سے ملے؟ میں نے کہا: یونس بن ابی اسحاق سے۔ انہوں نے پوچھا: انہوں نے تمہیں کیا سنایا؟ میں نے انہیں بتایا تو وہ کچھ دیر خاموش رہے، (کتاب کی عبارت کے مطابق) ایک جواب ’’ہم سے بکر بن ماعز نے بیان کیا‘‘ آیا، تو شعبہ نے کہا: کیا انہوں نے تمہیں ’’ہم سے ابن مسعود نے بیان کیا‘‘ نہیں کہا؟ ہم اس عبارت کا مفہوم مزید واضح نہیں لکھتے، اور اس سند پر حکم نہیں لکھتے۔',[11,12,13,14]),
 P('امام ذہبی نے کہا: ان کے دونوں بیٹے ان سے زیادہ مضبوط ہیں، اور وہ حسن الحدیث ہیں۔',[16]))
part('وفات',
 P('لوگوں نے کہا کہ ان کی وفات 159 ہجری میں ہوئی۔',[17]))
out=[{'replace':535,'ur':'یونس بن ابی اسحاق سبیعی رحمہ اللہ','ar':'يونس بن أبي إسحاق السبيعي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (7/23–25)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/485_yunus_ishaq.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
