#!/usr/bin/env python3
"""Writes tools/salaf/bio/777_yahya_hassan.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1820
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
 P('شہرت: امام، حافظ، قدوہ، ابو زکریا بکری، بصری پھر تنیسی، تنیس کے مقیم رحمہ اللہ۔ کہا جاتا ہے کہ ابن حیان کا اصل دمشق سے ہے۔ دحیم نے کہا کہ ان کی پیدائش 144 ہجری میں ہے۔',[0,1,2]),
 P('انہوں نے حماد بن سلمہ، عبد العزیز بن ماجشون، لیث بن سعد، مالک بن انس، سلیمان بن بلال، ابن ابی الموال، حماد بن زید، سلیمان بن موسیٰ زہری اور دوسروں سے روایت کی۔ وہ نیک علماء میں سے تھے۔',[3,4]),
 P('ان سے محمد بن وزیر دمشقی، امام شافعی (جو ان سے پہلے فوت ہوئے)، احمد بن صالح، جعفر بن مسافر، دحیم، محمد بن سہل بن عسکر اور دوسروں نے روایت کی۔',[5])),
part('علماء کے اقوال',
 P('عبد اللہ بن احمد نے اپنے والد سے نقل کیا: ثقہ، نیک آدمی۔ اثرم نے امام احمد سے نقل کیا: وہ ثقہ، صاحب حدیث تھے۔',[6,7]),
 P('عجلی نے کہا: وہ ثقہ، مامون، حدیث کے عالم تھے۔ نسائی نے کہا: ثقہ۔ ابو حاتم نے کہا: صالح الحدیث۔ امام ذہبی نے کہا: اگر ابو حاتم کو وہ پاتے تو کہتے: ثقہ، حجت۔',[8,9,10,11]),
 P('ابو سعید بن یونس نے کہا: وہ ثقہ، اچھی حدیث والے تھے، انہوں نے کتابیں لکھیں اور ان سے حدیث بیان کی۔',[15])),
part('وفات',
 P('حسن بن عبد العزیز جروی، ابن جریر طبری اور ابن یونس نے کہا: وہ 208 ہجری میں فوت ہوئے۔ ابن یونس نے اضافہ کیا کہ وہ رجب میں مصر میں فوت ہوئے، اور جس نے 207 ہجری کہا اسے وہم ہوا۔',[16,17])),
out=[{'replace':840,'ur':'یحییٰ بن حسان تنیسی رحمہ اللہ','ar':'يحيى بن حسان التنيسي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/777_yahya_hassan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
