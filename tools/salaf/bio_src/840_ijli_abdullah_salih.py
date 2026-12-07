#!/usr/bin/env python3
"""Writes tools/salaf/bio/840_ijli_abdullah_salih.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1918
S=segs(row(R));PG=locate(S)
def fn(sg):
    ps=sorted({PG[i][1] for i in sg});runs=[]
    for p in ps:
        if runs and p==runs[-1][1]+1: runs[-1][1]=p
        else: runs.append([p,p])
    return '{{سیر اعلام النبلاء، امام ذہبی، %d/%s}}'%(PG[sg[0]][0],'، '.join(str(a) if a==b else '%d–%d'%(a,b) for a,b in runs))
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
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
vol=PG[0][0]
part('شخصیت کا خلاصہ',
 P('شہرت: امام، ثقہ، مقرئ، ابو احمد عبداللہ بن صالح بن مسلم عجلی کوفی، حافظ احمد بن عبداللہ عجلی کے والد رحمہ اللہ۔ ان کی ولادت 141 ہجری میں ہوئی اور انہوں نے قرآن حمزہ زیات پر پڑھا۔',[0,1,2]),
 P('انہوں نے اسباط بن نصر، عبد الرحمٰن بن ثابت بن ثوبان، فضیل بن مرزوق، حماد بن سلمہ، شبیب بن شیبہ اور دوسروں سے روایت کی۔ ان سے بہت سی مخلوق نے روایت کی اور ان کا حلقہ تھا۔ ان کے بیٹے احمد عجلی، ابو حازم بن ابی غرزہ، احمد بن یحییٰ بلاذری، بشر بن موسیٰ، ابو زرعہ رازی اور دوسروں نے ان سے روایت کی۔ وہ بغداد آئے اور وہاں قرآن پڑھایا، ان پر طیب بن اسماعیل اور ابراہیم بن نصر رازی نے پڑھا۔',[3,4,6,11])),
part('جرح و تعدیل',
 P('یحییٰ بن معین نے عبد الخالق بن منصور کی روایت میں ان کی توثیق کی۔ ابو حاتم نے کہا: صدوق ہیں۔ ابن حبان نے کہا: مستقیم الحدیث ہیں۔ کہا جاتا ہے کہ امام بخاری نے ان سے روایت کی، مگر یہ درست نہیں، انہوں نے کاتب لیث سے روایت کی ہے۔ ان کی کوئی روایت کتب ستہ میں نہیں۔',[7,8,9,10,15])),
part('وفات',
 P('ان کے بیٹے احمد عجلی نے کہا: میرے والد 211 ہجری میں فوت ہوئے۔ امام ذہبی نے اس پر شبہ ظاہر کیا (اللہ بہتر جانتا ہے) کیونکہ ان کے بعض شاگردوں نے اس کے بعد حدیث سنی؛ ابو حاتم کے سفر کی ابتدا بھی بعد کی ہے۔ ہم نے کسی ایک سال کو اختیار نہیں کیا۔',[12,13,14])),
out=[{'replace':905,'ur':'عبداللہ بن صالح عجلی رحمہ اللہ','ar':'عبد الله بن صالح العجلي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/840_ijli_abdullah_salih.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
