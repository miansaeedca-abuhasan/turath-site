#!/usr/bin/env python3
"""Writes bios 3213."""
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
assert len(NS)==2302
NS=NS+[
{'ur':'ابو المعالی ثابت بن بندار دینوری بغدادی، بقال رحمہ اللہ','ar':'ثابت بن بندار بن إبراهيم الدينوري أبو المعالي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3213,'thabit_dinawari',4776,NS[2302]['ur'],NS[2302]['ar'],'',[
('تعارف',[
 ('ثابت بن بندار بن ابراہیم بن بندار دینوری، پھر بغدادی، کنیت ابو المعالی، «بقال» اور «ابن الحمامی» کے نام سے مشہور؛ امام ذہبی نے انہیں شیخ، امام، مقری، مجوّد، محدث، ثقہ اور بقیۃ المشایخ کہا۔ کہا گیا کہ ان کے دادا ابراہیم دینور میں حمام والے تھے۔',[0,9,12]),
 ('ان کی ولادت 416 ہجری میں ہوئی اور انہوں نے کم عمری میں علم کی طلب شروع کر دی؛ ان کا پہلا سماع 423 ہجری میں ہوا۔ انہوں نے ابو القاسم حرفی، ابو بکر برقانی، ابو علی بن شاذان، عثمان بن دوست، ابو علی بن دوما اور کئی لوگوں سے سنا، اور ابن صقر کاتب، ابو العلاء واسطی اور ابو ثعلب ملحمی وغیرہ پر قرآن پڑھا۔',[1,2,3,13]),
 ('ان پر ابو محمد سبط الخیاط، ابو الفضل احمد بن شنیف اور ایک جماعت نے قرأت کی؛ ان سے ان کے بیٹے یحییٰ بن ثابت (جنہوں نے ان سے «موطأ قعنبی» سنی)، اسماعیل بن سمرقندی، ابن ناصر، عبد الخالق یوسفی، ابو طاہر سلفی، شہدہ کاتبہ اور بہت سے لوگوں نے روایت کی، اور فقیہ نصر بن ابراہیم مقدسی نے اجازت کے ذریعے ان سے روایت کی۔',[4,5,6]),
]),
('ثناء اور وفات',[
 ('سمعانی نے کہا کہ میں نے اپنے والد کے ہاتھ سے لکھا ہوا پڑھا: ثابت ثابت (یعنی پکے اور درست)۔ عبد الوہاب انماطی نے کہا کہ وہ ثقہ، مامون، دین دار، سمجھ دار اور نیک تھے۔ ابن نجار نے کہا کہ وہ بڑے قراء اور ثقہ محدثین میں سے تھے، انہوں نے خود بہت سنا، اپنے ہاتھ سے لکھا، اور اپنی اکثر مسموعات روایت کیں۔',[7,8,11]),
 ('وہ جمادی الآخرہ 498 ہجری میں فوت ہوئے۔',[10]),
]),
])
