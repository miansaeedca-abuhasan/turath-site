#!/usr/bin/env python3
"""Writes tools/salaf/bio/399_sulayman_ali.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1178
S=segs(row(R));PG=locate(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 6/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
part('تعارف',
 P('امیر سلیمان بن علی، منصور کے چچا رحمہ اللہ۔ ان کی روایت نسائی اور ابن ماجہ میں ہے۔ انہوں نے اپنے والد اور عکرمہ سے روایت کی۔ ان سے ان کے بیٹے جعفر، عافیہ قاضی، محمد بن راشد مکحولی، اصمعی اور ان کی بیٹی زینب بنت سلیمان نے روایت کی۔',[0,1]),
 P('وہ بصرہ کے والی رہے۔ وہ سخی لوگوں میں سے تھے۔ ان کے دو بیٹے امیر محمد اور امیر جعفر ہیں۔',[2,5,8]))
part('سخاوت کی خبریں',
 P('کہا گیا ہے کہ وہ عرفہ کی شام سو غلام آزاد کرتے تھے۔ یہ بھی کہا گیا کہ بعض موسموں میں ان کے عطیات پچاس لاکھ درہم تک پہنچ گئے۔ ایک خبر میں ہے کہ وہ محل کی چھت پر تھے، چند عورتوں کو کہتے سنا: کاش امیر ہمیں دیکھ لیتے تو ہمیں غنی کر دیتے؛ تو انہوں نے ان کی طرف جواہر اور سونا پھینک دیا۔ ہم ان خبروں کی سند پر حکم نہیں لکھتے۔',[3,4,6]))
part('وفات',
 P('ان کی وفات جمادی الآخرہ 142 ہجری میں ہوئی۔',[7]))
out=[{'replace':449,'ur':'امیر سلیمان بن علی رحمہ اللہ','ar':'الأمير سليمان بن علي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/162–163)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/399_sulayman_ali.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
