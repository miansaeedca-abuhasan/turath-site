#!/usr/bin/env python3
"""Writes tools/salaf/bio/624_yahya_yaman.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1540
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
 P('شہرت: یحییٰ بن یمان عجلی کوفی رحمہ اللہ',[0]),
 P('کنیت: ابو زکریا',[0]),
 P('درجہ: امام، حافظ، صادق، عابد، مقری',[0]),
 P('وفات: 189 ہجری',[16]))
part('اساتذہ اور شاگرد',
 P('انہوں نے ہشام بن عروہ، منہال بن خلیفہ، اسماعیل بن ابی خالد اور ایک جماعت سے روایت کی، حمزہ زیات پر قرآن پڑھا، اور ثوری کی صحبت اختیار کی اور ان سے بہت روایت کی۔ وہ عمل کرنے والے علماء میں سے تھے۔',[1,2,3]),
 P('ان سے ان کے بیٹے داود حافظ، بشر بن حارث، ابو کریب، سفیان بن وکیع، علی بن حرب، حسن بن عرفہ اور بہت سے لوگوں نے روایت کی۔',[4]))
part('ائمہ کے اقوال',
 P('وکیع نے کہا: ہمارے ساتھیوں میں کوئی یحییٰ بن یمان سے زیادہ حدیث کا حافظ نہ تھا، وہ ایک مجلس میں پانچ سو احادیث یاد کر لیتے تھے، پھر بھول جاتے۔ ابن نمیر نے کہا: وہ جلد یاد کرنے والے اور جلد بھولنے والے تھے۔',[6,7]),
 P('ابن المدینی نے کہا: صدوق ہیں، انہیں فالج ہوا تو حافظہ بدل گیا۔ احمد بن حنبل نے کہا: حجت نہیں ہیں۔ ابن معین نے کہا: مجھے امید ہے کہ صدوق ہیں؛ ایک بار کہا: ضعیف ہیں؛ ایک بار کہا: ان میں کوئی حرج نہیں۔ نسائی وغیرہ نے کہا: قوی نہیں۔',[5,8,10,11,12,13]),
 P('امام ذہبی نے کہا: امام مسلم نے ان سے راضی ہو کر روایت لی، اور ان کی حدیث حسن کے درجے کی ہے۔ یعقوب بن شیبہ نے کہا: ثوری سے کثرت روایت میں انہیں اشجعی کے ساتھ شمار کیا جاتا ہے، اور لوگوں نے ان پر بہت غلطیوں کا انکار کیا۔ ابو بکر بن عیاش نے ان کا ذکر کیا تو کہا: وہ راہب ہیں۔',[9,14,15,17]))
part('وفات',
 P('امام ذہبی نے لکھا: وہ 189 ہجری میں فوت ہوئے، اور ان کے بیٹے داود 203 ہجری میں فوت ہوئے۔',[16,18]))
out=[{'replace':680,'ur':'یحییٰ بن یمان عجلی رحمہ اللہ','ar':'يحيى بن يمان العجلي رحمه الله (ت ١٨٩هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/624_yahya_yaman.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
