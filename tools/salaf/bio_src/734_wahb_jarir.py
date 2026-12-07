#!/usr/bin/env python3
"""Writes tools/salaf/bio/734_wahb_jarir.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1748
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
 P('شہرت: ابو العباس وہب بن جریر بن حازم ازدی بصری، حافظ، صدوق، امام رحمہ اللہ۔ ان کی پیدائش 130 ہجری کے بعد ہوئی۔',[0,1]),
 P('انہوں نے اپنے والد سے بہت روایت کی، اور ابن عون، ہشام بن حسان، قرہ بن خالد، عکرمہ بن عمار، شعبہ، غالب بن سلیمان، اسود بن شیبان، سلام بن ابی مطیع اور ہشام دستوائی وغیرہ سے بھی۔ ان سے امام احمد، اسحاق، یحییٰ، علی، عمرو بن علی، ابو خیثمہ، بُندار، عبد اللہ مسندی، عبد اللہ بن منیر، عقبہ بن مکرم، محمد بن رافع اور دوسرے بہت سے لوگوں نے روایت کی۔ امام احمد نے ان سے لکھنے کا حکم دیا اور اپنی «مسند» میں ان سے بہت روایت کی۔',[2,3,4,5]))
part('ائمہ کے اقوال اور وفات',
 P('ابن ابی حاتم نے کہا: میں نے اپنے والد سے ان کے بارے میں پوچھا تو کہا: صدوق۔ ان سے کہا گیا: وہب، روح اور عثمان بن عمر؟ تو کہا: وہب مجھے ان دونوں سے زیادہ پسند ہیں اور وہ صالح الحدیث ہیں۔',[6,7]),
 P('نسائی اور دوسروں نے کہا: ان میں کوئی حرج نہیں۔ یحییٰ بن معین نے کہا: ثقہ۔ عجلی نے کہا: بصری، ثقہ؛ عفان ان پر کلام کرتے تھے۔',[8,9,13]),
 P('وہ حج سے لوٹتے ہوئے مدینہ سے چھ میل کے فاصلے پر «منجشانیہ» میں فوت ہوئے اور انہیں اٹھا کر بصرہ لے جا کر دفن کیا گیا۔ ابن سعد نے کہا: وہ 206 ہجری میں فوت ہوئے۔',[10,12]))

out=[{'replace':793,'ur':'وہب بن جریر ازدی رحمہ اللہ','ar':'وهب بن جرير الأزدي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/734_wahb_jarir.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
