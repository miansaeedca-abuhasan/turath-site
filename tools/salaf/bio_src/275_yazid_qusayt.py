#!/usr/bin/env python3
"""Writes tools/salaf/bio/275_yazid_qusayt.json (Siyar row 1004)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1011
S=segs(row(R));PG=locate(S,60)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 5/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
N='ہم اس سند پر حکم نہیں لکھتے۔'
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})

















part('شخصیت کا خلاصہ',
 P('یزید بن عبد اللہ بن قسیط، کنیت ابو عبد اللہ، لیثی، مدنی، «اعرج» رحمہ اللہ کو امام ذہبی نے امام اور فقیہ لکھا ہے۔ ان کے نام کے ساتھ صحاح ستہ کی «ع» کی علامت درج ہے۔',[0])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابو ہریرہ، ابن عمر، عبید بن جریج، سعید بن مسیب اور عروہ بن زبیر رضی اللہ عنہم سے روایت کی۔',[1]),
 P('ان سے ابو صخر حمید بن زیاد، ابن اسحاق، مالک، ابن ابی ذئب، لیث بن سعد اور دوسرے لوگوں نے روایت کی۔ امام ذہبی نے لکھا کہ مالک نے ان سے تھوڑی روایت لی۔',[2,5])),
part('جرح و تعدیل',
 P('ابن اسحاق نے کہا: وہ ثقہ اور فقیہ تھے، ان کی امانت اور فقاہت کی وجہ سے کاموں میں ان سے مدد لی جاتی تھی۔ ابن سعد نے کہا: ثقہ اور کثیر الحدیث تھے۔',[3,8]),
 P('ابو حاتم نے کہا: وہ قوی نہیں۔ امام ذہبی نے لکھا ہے کہ ان کی حدیث کتب ستہ میں حسن ہے۔ یہ اقوال مختلف ہیں؛ ہم ان میں کسی ایک کو ترجیح نہیں دیتے۔',[4,7])),
part('وفات اور عمر',
 P('امام ذہبی کے مطابق ان کی وفات 122 ہجری میں ہوئی، اور کہا جاتا ہے کہ وہ نوے سال تک پہنچے۔',[6,9]))

out=[{'replace':325,'ur':'یزید بن عبد اللہ بن قسیط رحمہ اللہ','ar':'يزيد بن عبد الله بن قسيط رحمه الله (ت ١٢٢هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/266)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/275_yazid_qusayt.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
