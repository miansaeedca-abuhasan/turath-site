#!/usr/bin/env python3
"""Writes bio 1494..; Siyar only)."""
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
assert len(NS)==1823
NS=NS+[
{'ur':'ابو المحاسن اسعد بن علی، زیادی ہروی حنفی عابد رحمہ اللہ','ar':'الزيادي أبو المحاسن أسعد بن علي بن الموفق','grp':2},
{'ur':'ابو القاسم خضر بن حسین، ابن عبدان ازدی دمشقی رحمہ اللہ','ar':'ابن عبدان الخضر بن حسين بن عبد الله الأزدي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(2734,'zayadi',5161,NS[1823]['ur'],NS[1823]['ar'],'',[
('تعارف',[
 ('ابو المحاسن اسعد بن علی بن موفق زیادی، ہروی، حنفی؛ امام ذہبی نے انہیں رئیس، مسند اور عابد کہا۔ وہ مالین نامی بستی میں مقیم تھے۔',[0]),
]),
('اساتذہ اور شاگرد',[
 ('انہوں نے داؤدی سے «صحیح بخاری»، نیز «مسند دارمی» اور «مسند عبد بن حمید» سنی۔ ان سے سمعانی، ابن عساکر، محمد بن عبد الرحمٰن فامی اور دوسروں نے روایت کی۔',[1,2]),
]),
('اہل علم کے اقوال اور وفات',[
 ('امام سمعانی نے ذکر کیا کہ وہ ثقہ، صالح اور عبادت گزار تھے، اوراد پر مداومت کرتے، اپنے اوقات کو عبادت میں مشغول رکھتے اور مسلسل روزے رکھتے تھے۔ ان کی وفات 544 ہجری میں ہوئی اور اس وقت ان کی عمر پچاسی برس تھی۔',[3,4]),
]),
])
build(2735,'ibn_abdan',5166,NS[1824]['ur'],NS[1824]['ar'],'',[
('تعارف',[
 ('ابو القاسم خضر بن حسین بن عبد اللہ بن حسین بن عبید اللہ بن احمد بن عبدان ازدی، دمشقی، صفار؛ امام ذہبی نے انہیں شیخ کہا۔',[0]),
]),
('اساتذہ، شاگرد اور وفات',[
 ('انہوں نے اپنے والد، ابو القاسم بن ابی العلاء، سہل بن بشر، فقیہ نصر بن ابراہیم اور حسن بن ابی الحدید سے سنا، اور عبد العزیز کتانی سے ان کے پاس اجازت تھی۔ ان سے ابن عساکر، ان کے بیٹے قاسم، ابو المحاسن بن ابی لقمہ اور دوسروں نے روایت کی۔ ان کی وفات شعبان 543 ہجری میں ہوئی۔',[1,2,3]),
]),
])
