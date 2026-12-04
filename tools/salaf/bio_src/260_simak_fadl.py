#!/usr/bin/env python3
"""Writes tools/salaf/bio/260_simak_fadl.json (Siyar row 995)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=995
S=segs(row(R));PG=locate(S,60)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 5/%s}}'%(a if a==b else '%d–%d'%(a,b))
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




























part('شخصیت کا خلاصہ',
 P('سماک بن فضل خولانی صنعانی کو امام ذہبی نے "شیخ صدوق" لکھا ہے۔ ان کی روایات ابو داؤد، ترمذی اور نسائی میں ہیں۔',[0])),
part('اساتذہ اور شاگرد',
 P('وہ مجاہد، وہب بن منبہ اور ایک جماعت سے روایت کرتے تھے، اور ان سے معمر، شعبہ اور دوسرے حضرات نے روایت کی۔',[1,2])),
part('علماء کی رائے اور روایت',
 P('عبدالرزاق نے ثوری سے نقل کیا: سماک بن فضل کی کوئی حدیث اپنی صحت کی وجہ سے ساقط ہونے کے قریب نہیں ہوتی۔ نسائی نے انہیں ثقہ قرار دیا۔',[3,4]),
 P('ابو داؤد، ترمذی اور نسائی نے ان کی ایک ہی حدیث وہب سے، عبداللہ بن عمرو رضی اللہ عنہما سے ("میں قرآن کتنے دنوں میں پڑھوں؟") روایت کی، اور نسائی نے اسے وہب عن عمرو بن شعیب عن ابیہ عن جدہ کے طریق سے بھی ذکر کیا۔ سیر میں ان کی وفات کا سال مذکور نہیں۔',[5]))

out=[{'replace':310,'ur':'سماک بن فضل خولانی رحمہ اللہ','ar':'سماك بن الفضل الخولاني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/249)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/260_simak_fadl.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
