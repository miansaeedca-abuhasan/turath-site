#!/usr/bin/env python3
"""Writes tools/salaf/bio/612_abbad_abbad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1517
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
 P('شہرت: عباد بن عباد بن حبیب مہلبی ازدی عتکی بصری رحمہ اللہ، امیر مہلب بن ابی صفرہ کے پوتے',[0]),
 P('کنیت: ابو معاویہ',[0]),
 P('درجہ: حافظ، ثقہ',[0]),
 P('وفات: رجب 181 ہجری، بغداد',[9,11]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو جمرہ ضبعی، عاصم بن سلیمان، ہشام بن عروہ اور ایک جماعت سے روایت کی۔',[1]),
 P('ان سے مسدد، احمد بن حنبل، خلف بن ہشام، یحییٰ بن معین، قتیبہ بن سعید، احمد بن منیع، حسن بن عرفہ اور بہت سے لوگوں نے روایت کی۔',[2]),
 P('امام ذہبی نے کہا: وہ سردار، شریف، حجت اور اشراف کے عقلمندوں اور ان کے علماء میں سے تھے۔',[3]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین نے کہا: ثقہ ہیں، اور وہ عباد بن العوام سے زیادہ ثقہ اور زیادہ حدیث والے ہیں۔ یعقوب بن شیبہ نے کہا: ثقہ، صدوق ہیں۔ ابن سعد نے کہا: ثقہ ہیں، کبھی غلطی کرتے تھے؛ ایک دوسری روایت میں انہوں نے کہا: حدیث میں زیادہ قوی نہیں تھے۔',[7,8,10,5]),
 P('ابو حاتم نے کہا: ان سے حجت نہیں پکڑی جاتی؛ امام ذہبی نے اس پر کہا کہ ابو حاتم نے اپنی عادت کے مطابق سختی کی، اور صحیح کتب والوں نے ان سے حجت پکڑی ہے۔',[4,6]))
part('وفات',
 P('امام ذہبی نے کہا: ان کی وفات رجب 181 ہجری میں ہوئی، اور شاید وہ ستر سال پورے کر چکے تھے۔ بخاری نے سلیمان بن حرب سے نقل کیا کہ وہ حماد بن زید سے چھ ماہ پہلے فوت ہوئے۔',[11,12,13]))
out=[{'replace':666,'ur':'عباد بن عباد مہلبی رحمہ اللہ','ar':'عباد بن عباد المهلبي رحمه الله (ت ١٨١هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/612_abbad_abbad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
