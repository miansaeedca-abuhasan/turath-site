#!/usr/bin/env python3
"""Writes tools/salaf/bio/691_makhlad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1647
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
 P('شہرت: ابو محمد مخلد بن الحسین ازدی مہلبی بصری رحمہ اللہ، پھر مصیصہ کے رہنے والے؛ امام، کبیر، سرحدی علاقے کے شیخ۔',[0]),
 P('ان سے موسیٰ بن عقبہ، ہشام بن حسان، یونس بن یزید، اوزاعی اور کئی دوسروں نے روایت کی۔ ان سے حجاج بن محمد، حسن بن ربیع، ابو صالح محبوب فراء، مسیب بن واضح وغیرہ نے روایت کی۔',[1,2]))
part('ائمہ کے اقوال اور ان کا قول',
 P('احمد عجلی نے کہا: وہ ثقہ، نیک اور عقل مند آدمی ہیں۔ ابو داود نے کہا: وہ اپنے زمانے کے سب سے عقل مند آدمی تھے۔',[3,4]),
 P('سنید بن داود نے کہا: میں نے مخلد بن الحسین کو کہتے سنا: اللہ تعالیٰ نے بندوں کو جس چیز کی طرف بلایا، ابلیس نے اس میں دو باتوں سے رکاوٹ ڈالی، اسے پروا نہیں کہ ان میں سے کس میں کامیاب ہو: یا اس میں غلو یا اس سے کوتاہی۔',[6]),
 P('کہا جاتا ہے کہ ہارون الرشید نے ان سے پوچھا: آپ اور ہشام بن حسان کے درمیان کیا رشتہ ہے؟ انہوں نے کہا: وہ میرے بھائیوں کے والد ہیں (یعنی میری والدہ کے شوہر)۔ (اس روایت پر سیر میں سند کا حکم مذکور نہیں۔)',[5]))
part('وفات',
 P('کہا گیا ہے کہ ان کی وفات 191 ہجری میں ہوئی؛ اور یہ بھی کہا گیا ہے کہ 196 ہجری میں۔ ہم ان میں سے کسی کو ترجیح نہیں دیتے۔ امام ذہبی نے لکھا کہ صحیح مسلم کے مقدمے میں ان کا کچھ ذکر ہے۔',[7,8,9]))
out=[{'replace':748,'ur':'مخلد بن الحسین ازدی رحمہ اللہ','ar':'مخلد بن الحسين الأزدي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/691_makhlad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
