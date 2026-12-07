#!/usr/bin/env python3
"""Writes tools/salaf/bio/832_kathir_abdi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1906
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
 P('شہرت: حافظ، ثقہ، ابو عبداللہ محمد بن کثیر عبدی بصری رحمہ اللہ۔ ان کی حدیث تمام صحاح میں نقل ہوئی ہے۔',[0,3]),
 P('انہوں نے اپنے بھائی سلیمان بن کثیر سے (جو ان سے پچاس سال بڑے تھے اور زہری اور بڑے لوگوں سے ملے)، نیز شعبہ، سفیان ثوری، اسرائیل، ہمام بن یحییٰ اور دوسروں سے روایت کی۔ وہ صاحب حدیث و معرفت تھے، انہوں نے بصرہ اور کوفہ میں سماع کیا اور ان کی عمر لمبی ہوئی۔',[1,2,3]),
 P('ان سے امام بخاری نے اپنی صحیح میں، ابو داؤد نے اپنی سنن میں، محمد بن یحییٰ ذہلی، عبد بن حمید، عبداللہ دارمی، معاذ بن مثنیٰ اور دوسروں نے روایت کی۔',[4])),
part('جرح و تعدیل',
 P('ابو حاتم رازی نے کہا: صدوق ہیں۔ ابو حاتم ابن حبان نے کہا: فضل بن حباب نے ان سے روایت کی، وہ متقی، فاضل تھے، خضاب لگاتے تھے اور نوے سال جیے۔ ابن جنید ختلی نے یحییٰ بن معین سے نقل کیا کہ وہ اس لائق نہ تھے کہ ان سے لکھا جائے۔ امام ذہبی نے کہا: وہ ان لوگوں میں سے ہیں جو (جرح کے) پل کو پار کر گئے، ہمیں ان کی کوئی ایسی منکر چیز معلوم نہیں جس سے انہیں کمزور کہا جائے، اور بے شک ابو الولید ان سے زیادہ حافظ اور بلند ہیں۔',[5,7,8,9])),
part('وفات',
 P('امام بخاری نے کہا: ان کی وفات 223 ہجری میں ہوئی۔',[6])),
out=[{'replace':897,'ur':'محمد بن کثیر عبدی رحمہ اللہ','ar':'محمد بن كثير العبدي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/832_kathir_abdi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
