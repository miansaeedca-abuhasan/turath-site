#!/usr/bin/env python3
"""Writes tools/salaf/bio/680_yusuf_asbat.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1632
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
 P('شہرت: یوسف بن اسباط رحمہ اللہ؛ زاہد، بزرگ مشائخ میں سے، نصیحتوں اور حکمت کی باتوں والے۔',[0]),
 P('انہوں نے محل بن خلیفہ، ثوری اور زائدہ بن قدامہ سے روایت کی؛ ان سے مسیب بن واضح اور عبد اللہ بن خبیق وغیرہ نے روایت کی۔ وہ سرحدوں پر رباط کی نیت سے رہے۔',[1,2,3]))
part('ان کے اقوال',
 P('مسیب نے زہد کے بارے میں پوچھا تو فرمایا: یہ کہ تو حلال میں بھی زہد اختیار کرے؛ رہا حرام تو اگر تو نے اس کا ارتکاب کیا تو وہ تجھے عذاب دے گا۔',[4]),
 P('ان سے پوچھا گیا کہ تواضع کی انتہا کیا ہے؟ فرمایا: یہ کہ تو جس سے بھی ملے اسے اپنے سے افضل جانے۔',[5]),
 P('فرمایا: سچے کے لیے تین خصلتیں ہیں: مٹھاس، حسن (ملاحت) اور ہیبت۔',[6]),
 P('فرمایا: دل ذکر کے ٹھکانے بنائے گئے تھے مگر شہوات کے ٹھکانے بن گئے؛ شہوات کو صرف بے چین کر دینے والا خوف یا بے قرار کر دینے والا شوق مٹاتا ہے۔',[7]),
 P('فرمایا: تھوڑا ورع اور تواضع بہت زیادہ عمل کی کوشش سے کفایت کر جاتا ہے۔',[11]),
 P('ابن خبیق نے پوچھا کہ آپ ابن المبارک کو سلام کی اجازت کیوں نہیں دیتے؟ فرمایا: مجھے ڈر ہے کہ میں ان کا حق ادا نہ کر سکوں گا، اور میں ان سے محبت رکھتا ہوں۔',[8]))
part('اہل علم کے اقوال',
 P('شعیب بن حرب نے کہا: میں یوسف بن اسباط پر کسی کو مقدم نہیں کرتا۔',[10]),
 P('ابن معین نے انہیں ثقہ کہا؛ ابو حاتم نے کہا: ان سے احتجاج نہیں کیا جاتا؛ بخاری نے کہا: انہوں نے اپنی کتابیں دفن کر دیں تو ان کی حدیث ٹھیک طور پر نہیں آتی۔',[12,13,14]))
out=[{'replace':737,'ur':'یوسف بن اسباط رحمہ اللہ','ar':'يوسف بن أسباط رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/680_yusuf_asbat.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
