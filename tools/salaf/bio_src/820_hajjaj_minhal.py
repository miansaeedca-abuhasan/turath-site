#!/usr/bin/env python3
"""Writes tools/salaf/bio/820_hajjaj_minhal.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1892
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
 P('شہرت: حافظ، امام، قدوہ، عابد، حجت، ابو محمد حجاج بن منہال بصری انماطی رحمہ اللہ، محمد کے بھائی۔',[0]),
 P('انہوں نے قرہ بن خالد، شعبہ، جویریہ بن اسماء، ہمام بن یحییٰ، یزید بن ابراہیم تستری، دونوں حمادوں (حماد بن سلمہ اور حماد بن زید)، عبد العزیز بن ماجشون، مالک اور دوسروں سے روایت کی۔ ان سے امام بخاری، اور باقی ائمہ ایک واسطے سے، اسحاق کوسج، ابو محمد دارمی، عبد بن حمید، احمد بن فرات، اسحاق بن ابراہیم شاذان، محمد بن یحییٰ ذہلی، علی بن عبد العزیز، ابو مسلم کجی اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل اور اوصاف',
 P('ابو حاتم نے کہا: ثقہ، فاضل ہیں۔ احمد بن عبداللہ عجلی نے کہا: ثقہ، نیک آدمی تھے، دلال تھے اور ہر دینار میں سے ایک دانہ لیتے تھے۔ ایک مالدار خراسانی اہل حدیث آیا، اس نے ان کے ذریعے چادریں خریدیں تو تاجر نے انہیں تیس دینار دیے۔ انہوں نے پوچھا: یہ کیا ہے؟ اس نے کہا: آپ کی دلالی۔ انہوں نے کہا: تمہارے دینار میرے لیے اس مٹی سے بھی کم ہیں، مجھے ہر دینار میں سے ایک دانہ دو۔ چنانچہ انہوں نے ایک دینار اور کچھ حصہ لیا۔',[3,4,5,6]),
 P('خلف کردوس نے کہا: حجاج صاحب سنت تھے اور اسے ظاہر کرتے تھے۔',[7])),
part('وفات',
 P('خلف کردوس نے کہا کہ ان کی وفات 216 ہجری میں ہوئی، اور ابن سعد اور امام بخاری نے کہا کہ شوال 217 ہجری میں ہوئی۔',[7,8])),
out=[{'replace':885,'ur':'حجاج بن منہال انماطی رحمہ اللہ','ar':'حجاج بن منهال الأنماطي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/820_hajjaj_minhal.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
