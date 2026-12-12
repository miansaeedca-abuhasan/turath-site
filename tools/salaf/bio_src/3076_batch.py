#!/usr/bin/env python3
"""Writes bio 3076."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
N='ہم اس سند پر حکم نہیں لکھتے۔'
N='ہم اس سند پر حکم نہیں لکھتے۔'
def build(sid,fname,R,ur,ar,label,spec,grp=None):
    S=segs(row(R));PG=None
    for n_ in (45,40,60,25,80,100,15):
        try: PG=locate(S,n_);break
        except (Exception,SystemExit): pass
    if PG is None:
        try: PG=[None]+locate(S[1:],40);PG[0]=PG[1]
        except (Exception,SystemExit): pass
    assert PG,'locate failed'
    a_,b_=PG[0],PG[-1];label='مصدر: سیر اعلام النبلاء (%d/%s)'%(a_[0],a_[1] if a_==b_ else '%d–%d'%(a_[1],b_[1]))
    def fn(sg):
        ps=sorted({PG[i][1] for i in sg if i<len(PG)});runs=[]
        for p in ps:
            if runs and p==runs[-1][1]+1: runs[-1][1]=p
            else: runs.append([p,p])
        return '{{سیر اعلام النبلاء، امام ذہبی، %d/%s}}'%(PG[sg[0]][0],'، '.join(str(a) if a==b else '%d–%d'%(a,b) for a,b in runs))
    parts=[{'h':h,'p':[t.rstrip()+fn(sg) for t,sg in ps]} for h,ps in spec]
    out=[{'replace':sid,'ur':ur,'ar':ar,'arabic':{'book':'sh10906','row':R,'label':label},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
    json.dump(out,open('tools/salaf/bio/%d_%s.json'%(sid,fname),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(sid,'ok',len(parts),sum(len(p['p']) for p in parts),[PG[0],PG[-1]])
import json
NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
assert len(NS)==2165
NS=NS+[
{'ur':'بہاء الدین ابو الحسن علی بن ہبۃ اللہ، ابن الجمیزی لخمی مصری شافعی رحمہ اللہ','ar':'ابن الجميزي علي بن هبة الله بن سلامة اللخمي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3076,'ibn_jummayzi',6079,NS[2165]['ur'],NS[2165]['ar'],'',[
('تعارف',[
 ('علی بن ہبۃ اللہ بن سلامہ بن مسلم لخمی، مصری، شافعی، خطیب اور مدرس، کنیت ابو الحسن، لقب بہاء الدین، «ابن الجمیزی»؛ شیخ ابو الفوارس جمیزی کے نواسے۔ امام ذہبی نے انہیں مصری علاقوں کے شیخ، علامہ، مفتی اور مقرئ کہا۔ ان کی ولادت یوم النحر 559 ہجری کو مصر میں ہوئی۔',[0,1]),
]),
('طلب علم',[
 ('انہوں نے بچپن میں قرآن یاد کیا اور ان کے والد انہیں سفر پر لے گئے؛ 568 ہجری میں حافظ ابن عساکر سے سنا اور بغداد میں شہدہ کاتبہ سے۔ انہوں نے ابو الحسن بطائحی اور قاضی شرف الدین ابن ابی عصرون پر قراءات عشرہ پڑھیں، ان سے فقہ پڑھی اور ان سے بہت لیا۔',[2,3]),
 ('انہوں نے عبد الحق یوسفی، یحییٰ ابن سقلاطونی اور محمد بن نسیم سے بھی سنا، اور جلدی کرتے ہوئے ابو طاہر سلفی، ابو طالب لخمی، ابن عوف اور ابن بری نحوی سے سنا؛ شاطبی پر کئی ختم پڑھے۔ فقہ انہوں نے عراقی اور شہاب طوسی سے بھی پڑھی، مذہب میں مہارت حاصل کی، قاہرہ کی جامع میں خطبہ دیا اور علم کی مشیخت ان پر ختم ہوئی۔',[4,5,6]),
]),
('شاگرد، اوصاف اور وفات',[
 ('انہوں نے دمشق، مکہ، قاہرہ اور قوص میں بہت روایت کی۔ ان سے برزالی، منذری، ابن نجار، دمیاطی، ابن صیرفی، فخر توزری، امین محمد ابن نحاس، رضی طبری، ابن شیرازی، ابو الفتح قرشی اور امام ذہبی کے بہت سے شیوخ نے روایت کی۔ وہ نوے برس سے کچھ اوپر جیے۔',[7]),
 ('امام ذہبی نے انہیں فتووں میں درست، بھرپور جلالت والے، حسن تصون والے اور اپنے زمانے کے مسند کہا۔ وہ 24 ذو الحجہ 649 ہجری کو فوت ہوئے۔',[8,9]),
]),
])
