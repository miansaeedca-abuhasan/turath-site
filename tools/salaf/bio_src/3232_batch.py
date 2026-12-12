#!/usr/bin/env python3
"""Writes bio 3232."""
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
assert len(NS)==2321
NS=NS+[
{'ur':'ابو المحاسن مسعود بن محمد بن غانم غانمی ہروی رحمہ اللہ','ar':'الغانمي أبو المحاسن مسعود بن محمد بن غانم','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3232,'ghanimi',5277,NS[2321]['ur'],NS[2321]['ar'],'',[
('تعارف',[
 ('مسعود بن محمد بن غانم بن محمد غانمی ہروی، کنیت ابو المحاسن؛ امام ذہبی نے انہیں امام، فقیہ، عابد اور ادیب کہا۔ وہ طوس میں 464 ہجری میں پیدا ہوئے۔',[0,1]),
 ('انہیں امام ابو القاسم قشیری اور ابو صالح مؤذن نے اجازت دی؛ انہوں نے ابو اسحاق ابراہیم بن محمد اصبہانی اور ایک جماعت سے سنا، اور «مسند الہیثم شاشی» ابو القاسم احمد بن محمد خلیلی سے سنی۔',[2,3,4]),
 ('ان سے ابن عساکر، سمعانی، تاج مسعودی اور سمعانی کے بیٹے عبد الرحیم نے روایت کی؛ عبد الرحیم نے ان سے «مسند شاشی» اور «رسالہ قشیریہ» سنی۔',[5,6]),
 ('ابو سعد سمعانی نے کہا: وہ امام، پرہیز گار اور بہت عبادت کرنے والے تھے؛ انہوں نے اپنے والد کے کھانے سے اس بنا پر پرہیز کیا کہ وہ حکومت کے کاموں سے ملا ہوا تھا؛ انہوں نے عمر اطاعت میں گزاری، وہ تیزی سے نظم کہہ لیتے تھے، اور ربیع الاول 553 ہجری میں فوت ہوئے۔',[7]),
]),
])
