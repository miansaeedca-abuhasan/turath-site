#!/usr/bin/env python3
"""Writes tools/salaf/bio/242_muhammad_amr_ata.json (Siyar row 977)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=977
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
 P('محمد بن عمرو بن عطاء عامری، کنیت ابو عبداللہ، قرشی، عامری، مدنی تھے۔ امام ذہبی نے انہیں امام اور ثقہ راویوں میں سے ایک لکھا ہے۔',[0])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو حمید ساعدی رضی اللہ عنہ سے دس صحابہ کی موجودگی میں رسول اللہ صلی اللہ علیہ وسلم کی نماز کی کیفیت کے بارے میں روایت کی۔ نیز ابو ہریرہ، ابو قتادہ، ابن عباس رضی اللہ عنہم، سعید بن مسیب اور ایک جماعت سے روایت کی۔',[1,2]),
 P('ان سے محمد بن عمرو بن حلحلہ، عمرو بن یحییٰ مازنی، ولید بن کثیر، ابن عجلان، محمد بن اسحاق، عبدالحمید بن جعفر، ابن ابی ذئب اور دوسرے حضرات نے روایت کی۔',[3])),
part('علماء کی رائے اور وفات',
 P('ابن سعد نے کہا: ان کی شخصیت باوقار اور مروّت والی تھی، لوگ آپس میں کہا کرتے تھے کہ ان کی ہیئت، عقل اور کمال کی وجہ سے خلافت ان کے پاس پہنچے گی۔ انہوں نے ابن عباس رضی اللہ عنہما وغیرہ سے ملاقات کی، وہ ثقہ تھے اور ان کی احادیث ہیں۔',[4]),
 P('ان کی وفات ہشام بن عبدالملک کی خلافت کے آخر میں ہوئی۔ امام ذہبی نے سال کی صراحت نہیں کی، اس لیے ہم بھی کوئی سال نہیں لکھتے۔',[5]))

out=[{'replace':292,'ur':'محمد بن عمرو بن عطاء عامری رحمہ اللہ','ar':'محمد بن عمرو بن عطاء العامري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/225–226)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/242_muhammad_amr_ata.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
