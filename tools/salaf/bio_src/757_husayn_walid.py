#!/usr/bin/env python3
"""Writes tools/salaf/bio/757_husayn_walid.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1783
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
 P('شہرت: ابو عبد اللہ حسین بن ولید قرشی (ان کے موالی میں سے)، نیشاپوری رحمہ اللہ۔ امام، حجت، خراسان کے شیخ۔ ان کی پیدائش 130 ہجری کے بعد (یا اس سے کچھ پہلے) ہوئی۔',[0,1]),
 P('انہوں نے ابن جریج، عکرمہ بن عمار، عیسیٰ بن طہمان، شعبہ، سفیان، سعید بن عبد العزیز، عبد الرحمٰن بن غسیل، ابراہیم بن طہمان، عبد العزیز بن ابی رواد، مالک بن انس، مالک بن مغول اور حجاز، عراق، خراسان اور شام میں ان کے طبقے سے سنا۔ انہوں نے علم جمع کیا، تصنیف کی اور اہل حدیث پر مال خرچ کیا۔',[2,3]),
 P('ان سے احمد بن ازہر، احمد بن حنبل، احمد بن حفص، حمید بن زنجویہ، سلمہ بن شبیب، ابو احمد فراء، محمد بن رافع، ذہلی اور بہت سے لوگوں نے روایت کی۔',[4]))
part('ائمہ کے اقوال اور وفات',
 P('حاکم نے ان کا ذکر کیا اور کہا: ابو عبد اللہ فقیہ، مامون، اپنے زمانے میں ہمارے شہر کے شیخ؛ وہ لوگوں میں سب سے زیادہ سخی، سب سے زیادہ پرہیزگار اور قرآن کے سب سے بڑے قاری تھے۔ انہوں نے کسائی اور عیسیٰ بن طہمان پر قرآن پڑھا؛ وہ ہر تین سال میں ایک بار جہاد کرتے اور ہر پانچ سال میں ایک بار حج کرتے تھے۔',[5,6,7]),
 P('احمد بن حنبل نے کہا: وہ ثقہ تھے، اور ان کی خیر کے ساتھ تعریف کی۔ کہا گیا ہے کہ وہ اہل حدیث کو فالودہ کھلاتے اور ان سے صلہ رحمی کرتے؛ وہ باوقار، مالدار، سخی، فقیہ اور بڑی شان والے تھے۔',[8,9]),
 P('محمد بن عبد الوہاب فراء نے کہا: وہ 202 ہجری میں فوت ہوئے، اور امام بخاری نے کہا: 203 ہجری میں۔ امام ذہبی نے کہا: ان سے نسائی نے روایت لی اور بخاری نے ان کی تعلیقاً روایت نقل کی۔',[10,11,12]))
out=[{'replace':816,'ur':'حسین بن ولید نیشاپوری رحمہ اللہ','ar':'حسين بن الوليد النيسابوري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/757_husayn_walid.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
