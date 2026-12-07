#!/usr/bin/env python3
"""Writes tools/salaf/bio/829_ibn_raja_ghudani.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1903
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
 P('شہرت: امام، محدث، صادق، ابو عمر غدانی بصری رحمہ اللہ۔ کہا گیا کہ ان کی کنیت ابو عمرو ہے۔ ان کے دادا کے نام میں اختلاف ہے: کہا گیا مثنیٰ اور کہا گیا عمر۔',[0,1,2]),
 P('انہوں نے شعبہ، اسرائیل، عاصم بن محمد بن زید، ہمام، عکرمہ بن عمار، عمران بن داور قطان، شیبان نحوی، سعید بن سلمہ اور دوسروں سے روایت کی۔ ان سے امام بخاری، ابو حاتم سجستانی، خلیفہ بن خیاط، ابو بکر اثرم، رجاء بن مرجی، ابو قلابہ رقاشی، عثمان دارمی اور دوسروں نے روایت کی۔',[3,4])),
part('جرح و تعدیل',
 P('یحییٰ بن معین نے کہا: وہ صدوق شیخ تھے، ان میں کوئی حرج نہیں۔ ابو زرعہ سے ان کے بارے میں پوچھا گیا تو کہا: اسرائیل سے ان کی حدیث اچھی ہے، اور وہ ان کی تعریف کرتے رہے۔ ابو حاتم نے کہا: ثقہ اور پسندیدہ تھے۔ علی بن مدینی نے کہا: اہل بصرہ دو آدمیوں کی عدالت پر متفق ہوئے: ابو عمر حوضی اور عبداللہ بن رجاء۔ نسائی نے کہا: ان میں کوئی حرج نہیں۔',[5,6,7,10,11]),
 P('عمرو بن علی نے کہا: صدوق ہیں مگر غلطی اور تصحیف بہت کرتے ہیں، حجت نہیں۔ امام ذہبی نے کہا: امام بخاری نے اپنی صحیح میں ان سے حجت لی ہے، اور نسائی اور ابن ماجہ نے بھی ان کی حدیث نقل کی ہے۔',[12,13])),
part('وفات',
 P('کہا گیا: وہ 219 ہجری کے آخر ذی الحجہ میں فوت ہوئے۔ مطین وغیرہ نے کہا: 220 ہجری میں، اور کہا گیا کہ اسی سال کے محرم میں۔ ہم نے ان میں سے کسی ایک کو اختیار نہیں کیا۔',[14,15,16])),
out=[{'replace':894,'ur':'عبد اللہ بن رجاء غدانی رحمہ اللہ','ar':'عبد الله بن رجاء الغداني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/829_ibn_raja_ghudani.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
