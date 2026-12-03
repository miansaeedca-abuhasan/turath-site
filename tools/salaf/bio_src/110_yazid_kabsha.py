#!/usr/bin/env python3
"""Writes tools/salaf/bio/110_yazid_kabsha.json (Siyar row 811)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=811
S=segs(row(R));PG=locate(S,25)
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
 P('شہرت: یزید بن ابی کبشہ بتلہی رحمہ اللہ؛ علامت (خ)',[0]),
 P('درجہ: بڑے امیروں میں سے؛ تابعین میں شمار کیے گئے',[0,2]),
 P('نام: ان کے والد کا نام جبریل بن یسار ہے',[1]),
 P('وفات: سندھ میں، سو ہجری سے پہلے',[6]))
part('اساتذہ اور شاگرد',
 P('امام ذہبی نے لکھا: انہوں نے اپنے والد ابو کبشہ سکسکی اور مروان بن حکم سے روایت کی۔',[3]),
 P('ان سے معاویہ بن قرہ، حکم، ابو بشر اور ابراہیم سکسکی نے روایت کی۔',[4]))
part('عہدے اور امارت',
 P('امام ذہبی نے لکھا: وہ سکاسک کے سردار اور عبد الملک کی پولیس کے سربراہ تھے، غزوات پر والی بنائے گئے، پھر ولید کی طرف سے دونوں عراق (کوفہ اور بصرہ) کی امارت ان کے سپرد ہوئی۔',[5]),
 P('جب سلیمان خلیفہ بنے تو انہوں نے انہیں سندھ کے خراج پر مقرر کیا اور ان کا رتبہ کچھ کم ہو گیا، پھر سندھ ہی میں سو ہجری سے پہلے ان کی اجل آ پہنچی۔',[6]))
part('روایت',
 P('امام ذہبی نے لکھا: ان کی روایت ہمیں «سہو» کے باب میں یحییٰ بن معین کے نسخے میں ملی۔ اور یہ منقول ہے کہ وہ سفر میں روزہ رکھتے تھے، حجاج کے بعد انہوں نے دونوں عراق کی امارت سنبھالی، وہ بڑی شان والے تھے رحمہ اللہ، اور بہت کم روایت کرتے تھے۔',[7]),
 P('ان کا ذکر صحیح بخاری میں روزے کے باب میں ہے۔',[8]))
part('وفات',
 P('امام ذہبی نے لکھا: سلیمان کی خلافت میں سندھ میں ان کی وفات ہوئی، سو ہجری سے پہلے؛ اس سے زیادہ کوئی سن مذکور نہیں۔',[6]))
out=[{'replace':160,'ur':'یزید بن ابی کبشہ بتلہی رحمہ اللہ','ar':'يزيد بن أبي كبشة البتلهي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/110_yazid_kabsha.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',len(parts),'parts',PG[0],PG[-1])
