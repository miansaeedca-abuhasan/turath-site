#!/usr/bin/env python3
"""Writes tools/salaf/bio/218_muhammad_yahya.json (Siyar row 951)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=951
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
 P('شہرت: محمد بن یحییٰ بن حبان بن منقذ بن عمرو انصاری، نجاری، مازنی، مدنی؛ کنیت ابو عبد اللہ۔ امام ذہبی نے انہیں یوں بیان کیا: امام، فقیہ، حجت؛ وہ اس صحابی (سیدنا حبان بن منقذ رضی اللہ عنہ) کے پوتے ہیں جو خرید و فروخت میں دھوکا کھا جاتے تھے اور کہتے تھے: «لا خلابۃ» (دھوکا نہیں)۔ سیر کے متن میں ان کے نام کے ساتھ «ع» کی علامت ہے، یعنی چھ کتابوں میں ان کی روایات ہیں۔',[0]),
 P('ان کی ولادت 47 ہجری میں ہوئی۔',[1]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عمر، رافع بن خدیج، انس بن مالک، عبد اللہ بن محیریز، عمرو بن سلیم زرقی، عبد الرحمن اعرج اور اپنے چچا واسع بن حبان رضی اللہ عنہم و رحمہم اللہ سے روایت کی۔',[2]),
 P('ان سے ربیعہ الرأی، عبید اللہ بن عمر، محمد بن عجلان، عمرو بن یحییٰ مازنی، مالک، ابن اسحاق، لیث اور بہت سے دوسروں نے روایت کی۔',[3]))
part('علماء کے اقوال اور وفات',
 P('امام ذہبی نے لکھا: وہ ایسے امام ہیں جن کی ثقاہت پر اتفاق ہے۔ واقدی نے کہا: ان کا فتویٰ کا ایک حلقہ تھا، وہ ثقہ اور کثیر الحدیث تھے، اور 74 برس جیے۔',[4,5]),
 P('امام ذہبی نے لکھا: ایک جماعت نے ان کی وفات 121 ہجری میں بتائی ہے، اور وہ امام مالک رحمہ اللہ کے نمایاں شیوخ میں سے ہیں۔',[6]))
out=[{'replace':268,'ur':'محمد بن یحییٰ بن حبان رحمہ اللہ','ar':'محمد بن يحيى بن حبان رحمه الله (ت ١٢١هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/186–187)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/218_muhammad_yahya.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
