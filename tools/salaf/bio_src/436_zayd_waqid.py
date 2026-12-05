#!/usr/bin/env python3
"""Writes tools/salaf/bio/436_zayd_waqid.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1226
S=segs(row(R));PG=locate(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 6/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
 P('زید بن واقد قرشی (ان کے آزاد کردہ)، ابو عمر، اور کہا گیا: ابو عمرو، دمشقی، فقیہ رحمہ اللہ۔ انہوں نے جبیر بن نفیر، کثیر بن مرہ، حزام بن حکیم بن حزام، بسر بن عبیداللہ، مکحول اور دیگر سے روایت کی۔ ان سے صدقہ بن خالد، سوید بن عبدالعزیز، یحییٰ بن حمزہ، صدقہ بن عبداللہ سمین، محمد بن عیسیٰ بن سمیع، ولید بن مسلم اور دیگر نے روایت کی۔',[0,1,2]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین وغیرہ نے ان کی توثیق کی۔ ابو حاتم نے کہا: ان میں کوئی حرج نہیں۔ کہا گیا کہ وہ قدری تھے، مگر یہ بات صحیح نہیں۔',[3,4,5]),
 P('ولید نے ان سے روایت کی کہ انہوں نے کہا: میں نے وہ سر دیکھا جس کے بارے میں کہا جاتا ہے کہ وہ یحییٰ علیہ السلام کا سر ہے، وہ تازہ تھا گویا ابھی قتل کیا گیا ہو۔ ہم اس سند پر حکم نہیں لکھتے۔',[6]))
part('وفات',
 P('حسن بن محمد بن بکار نے کہا: زید بن واقد 138 ہجری میں فوت ہوئے۔',[7]))
out=[{'replace':487,'ur':'زید بن واقد دمشقی رحمہ اللہ','ar':'زيد بن واقد الدمشقي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/296–297)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/436_zayd_waqid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
