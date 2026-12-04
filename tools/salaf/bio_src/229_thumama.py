#!/usr/bin/env python3
"""Writes tools/salaf/bio/229_thumama.json (Siyar row 963)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=963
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
 P('شہرت: ثمامہ بن عبد اللہ بن انس بن مالک انصاری؛ وہ سیدنا انس بن مالک رضی اللہ عنہ کے پوتے ہیں۔ سیر کے متن میں ان کے نام کے ساتھ «ع» کی علامت ہے، یعنی چھ کتابوں میں ان کی روایات ہیں۔',[0]))
part('علم اور قضاء',
 P('امام ذہبی نے لکھا: وہ سچے علماء میں سے تھے، بصرہ کے قاضی بنے، اور کہا کرتے تھے: میں نے اپنے دادا کی صحبت تیس سال اختیار کی۔',[2]))
part('اساتذہ اور شاگرد',
 P('انہوں نے اپنے دادا (انس رضی اللہ عنہ) اور براء بن عازب رضی اللہ عنہ سے روایت کی۔',[0]),
 P('ان سے ابن عون، معمر، عزرہ بن ثابت، معاویہ بن عبد الکریم ضال، ابو عوانہ اور کئی دوسرے لوگوں نے روایت کی۔',[1]))
out=[{'replace':279,'ur':'ثمامہ بن عبداللہ بن انس رحمہ اللہ','ar':'ثمامة بن عبد الله بن أنس رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/204–205)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/229_thumama.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
