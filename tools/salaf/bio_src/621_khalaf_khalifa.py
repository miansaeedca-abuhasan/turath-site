#!/usr/bin/env python3
"""Writes tools/salaf/bio/621_khalaf_khalifa.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1531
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
 P('شہرت: خلف بن خلیفہ بن صاعد اشجعی رحمہ اللہ (ان کے موالی میں سے)',[0]),
 P('کنیت: ابو احمد',[0]),
 P('درجہ: امام، معمر',[0]),
 P('رہائش: کوفی، واسط میں اترے، پھر بغداد منتقل ہوئے',[0]),
 P('وفات: 181 ہجری',[12]))
part('اساتذہ اور شاگرد',
 P('بعض لوگ انہیں صغار تابعین میں شمار کرتے ہیں کیونکہ انہوں نے ذکر کیا کہ انہوں نے عمرو بن حریث رضی اللہ عنہ کو دیکھا تھا۔ امام ذہبی نے کہا: یہ بات کہ عمر بن عبد العزیز نے ان کا وظیفہ مقرر کیا جب وہ آٹھ سال کے تھے، اس دیکھنے کی نفی کرتی ہے۔',[1,10,11]),
 P('انہوں نے اپنے والد، محارب بن دثار، ابو بشر جعفر بن ایاس، حفص ابن اخی انس، ابو ہاشم رمانی اور کئی لوگوں سے روایت کی۔',[2]),
 P('ان سے قتیبہ، علی بن حجر، شریح بن یونس اور حسن بن عرفہ نے روایت کی، اور بڑوں میں سے ہشیم نے بھی ان سے روایت کی۔',[3,4]))
part('ائمہ کے اقوال',
 P('ابو حاتم نے کہا: صدوق ہیں۔ ابن معین نے کہا: ان میں کوئی حرج نہیں۔ ابن عدی نے کہا: مجھے امید ہے کہ ان میں کوئی حرج نہیں۔',[5,6,9]),
 P('ابن سعد نے کہا: وفات سے پہلے ان کا حافظہ بدل گیا اور اختلاط ہو گیا۔ احمد بن حنبل نے کہا: میں نے انہیں دیکھا، ایک شخص نے انہیں بٹھایا تو وہ چیخ پڑے؛ ان سے کسی حدیث کے بارے میں پوچھا گیا تو میں ان کا کلام نہ سمجھ سکا۔',[7,8]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ 181 ہجری میں فوت ہوئے۔',[12]))
out=[{'replace':677,'ur':'خلف بن خلیفہ اشجعی رحمہ اللہ','ar':'خلف بن خليفة الأشجعي رحمه الله (ت ١٨١هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/621_khalaf_khalifa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
