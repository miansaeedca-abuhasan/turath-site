#!/usr/bin/env python3
"""Writes bios 3215-3216."""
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
assert len(NS)==2304
NS=NS+[
{'ur':'ابو الخیر عبد اللہ بن مرزوق اصم ہروی رحمہ اللہ','ar':'ابن مرزوق أبو الخير عبد الله بن مرزوق الأصم','grp':2},
{'ur':'ابو محمد عبد الرحمٰن بن احمد بن علی ابن صابر سلمی دمشقی رحمہ اللہ','ar':'ابن صابر أبو محمد عبد الرحمن بن أحمد بن علي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3215,'ibn_marzuq_asamm',4872,NS[2304]['ur'],NS[2304]['ar'],'',[
('تعارف',[
 ('عبد اللہ بن مرزوق اصم ہروی، کنیت ابو الخیر، شیخ الاسلام (انصاری) کے آزاد کردہ؛ امام ذہبی نے انہیں حافظ، مفید اور رحلہ کرنے والا کہا۔ انہوں نے ابو عمر ملیحی، احمد بن ابی نصر کوفانی، ابو القاسم بن بسری، عبد الرحمٰن بن مندہ اور ان کے طبقے سے سنا، اور بہت جمع کیا اور خوب محفوظ رکھا۔',[0,1]),
 ('ان سے ہبۃ اللہ سقطی، ابو موسیٰ مدینی اور ایک جماعت نے روایت لی۔ اسماعیل تیمی نے کہا: وہ حافظ اور پختہ ہیں۔ وہ جمادی الآخرہ 507 ہجری میں چھیاسٹھ برس کی عمر میں فوت ہوئے۔',[2,3,4]),
]),
])
build(3216,'ibn_sabir_dimashqi',4898,NS[2305]['ur'],NS[2305]['ar'],'',[
('تعارف',[
 ('عبد الرحمٰن بن احمد بن علی بن صابر سلمی دمشقی، کنیت ابو محمد، «ابن سیدہ» کے نام سے بھی معروف؛ امام ذہبی نے انہیں امام، محدث اور دمشق کا مفید کہا۔ انہوں نے ابو القاسم بن ابی العلاء مصیصی، ابو عبد اللہ بن ابی الحدید، فقیہ نصر اور ان کے طبقے سے سنا؛ ان سے سلفی، ابن عساکر اور ان کے بیٹے ابو المعالی عبد اللہ بن صابر نے روایت لی۔',[0,1,2]),
 ('ابن عساکر نے کہا: ہم نے ان کی قرأت پر بہت کچھ سنا، اور وہ ثقہ اور محتاط تھے۔ وہ پچاس برس جیے اور رمضان 511 ہجری میں فوت ہوئے۔',[3]),
]),
])
