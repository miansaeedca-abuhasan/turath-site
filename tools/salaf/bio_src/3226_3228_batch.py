#!/usr/bin/env python3
"""Writes bios 3226-3228."""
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
assert len(NS)==2315
NS=NS+[
{'ur':'ابو عبد اللہ حامد بن ابی الفتح احمد بن محمد مدینی رحمہ اللہ','ar':'حامد بن أبي الفتح أحمد بن محمد المديني','grp':2},
{'ur':'ابو الفتح حمزہ بن محمد بن بحسول ہمذانی رحمہ اللہ','ar':'حمزة بن محمد بن بحسول أبو الفتح الهمذاني','grp':2},
{'ur':'ابو محمد عبدان بن زرین بن محمد دوینی، مقرئ رحمہ اللہ','ar':'عبدان أبو محمد بن زرين بن محمد الدويني','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3226,'hamid_madini',5192,NS[2315]['ur'],NS[2315]['ar'],'',[
('تعارف',[
 ('حامد بن ابی الفتح احمد بن محمد مدینی، کنیت ابو عبد اللہ؛ امام ذہبی نے انہیں حافظ اور طلبۂ علم کے نمایاں افراد میں سے لکھا۔ انہوں نے ابو علی حداد، یحییٰ بن مندہ، ہبۃ اللہ بن حصین اور ان کے طبقے سے سنا۔ ان سے سمعانی، عبد الخالق بن اسد اور سمعانی کے بیٹے عبد الرحیم نے روایت کی۔',[0,1,2]),
 ('وہ عبادت گزار اور زاہد علماء میں سے تھے۔ ابو موسیٰ مدینی نے کہا: وہ یزد میں شعبان 549 ہجری میں فوت ہوئے۔',[3,4]),
]),
])
build(3227,'hamza_hamadhani',5193,NS[2316]['ur'],NS[2316]['ar'],'',[
('تعارف',[
 ('حمزہ بن محمد بن بحسول، کنیت ابو الفتح ہمذانی؛ امام ذہبی نے انہیں امام اور مفید کہا۔ وہ ہرات میں اترے، پھر بلخ میں مقیم ہوئے۔',[0]),
 ('سمعانی نے ان کا ذکر کر کے کہا: وہ حدیث کی سندوں کو پہچاننے والے تھے، بہت سفر کیا اور بغداد آئے۔ انہوں نے ابو القاسم بن بیان، ابن نبہان، غانم برجی، حداد اور بہت سے لوگوں سے سنا۔',[1]),
 ('انہوں نے بلخ میں املاء کی مجلس قائم کی؛ لوگوں نے ہرات میں ان کی قراءت سے بہت کچھ سنا۔ وہ ربیع الاول 549 ہجری میں بلخ میں فوت ہوئے۔',[2]),
]),
])
build(3228,'abdan_duwayni',5198,NS[2317]['ur'],NS[2317]['ar'],'',[
('تعارف',[
 ('عبدان بن زرین بن محمد دوینی، کنیت ابو محمد، مقرئ؛ نابینا تھے اور دمشق میں اترے۔ انہوں نے فقیہ نصر اور ابو البرکات بن طاؤوس سے روایت کی۔ ان سے حافظ ابن عساکر، ان کے بیٹے قاسم اور ابو المحاسن بن ابی لقمہ نے روایت کی۔ وہ 544 ہجری میں فوت ہوئے۔',[0,1,2,3]),
]),
])
