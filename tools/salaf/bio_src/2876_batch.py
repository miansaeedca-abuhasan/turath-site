#!/usr/bin/env python3
"""Writes bio 2876."""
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
assert len(NS)==1965
NS=NS+[
{'ur':'ابو محمد ضیاء الدین عبد الملک بن زید، دولعی موصلی رحمہ اللہ','ar':'الدولعي عبد الملك بن زيد بن ياسين التغلبي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(2876,'dawlai',5581,NS[1965]['ur'],NS[1965]['ar'],'',[
('تعارف',[
 ('ضیاء الدین عبد الملک بن زید بن یاسین بن زید بن قائد تغلبی، ارقمی، موصلی، دولعی؛ امام ذہبی نے انہیں شیخ، امام، عالم، مفتی اور دمشق کے خطیب کہا۔ ان کی ولادت 507 ہجری میں ہوئی۔ دولعیہ موصل کی بستیوں میں سے ہے۔',[0,1,7]),
]),
('اساتذہ اور شاگرد',[
 ('انہوں نے بغداد میں ابو الفتح عبد الملک کروخی سے «جامع ترمذی» اور علی بن احمد بن محمویہ یزدی سے «سنن نسائی» سنی۔ بغداد میں فقہ پڑھی اور مہارت پائی، پھر دمشق میں رہے اور وہاں فقیہ فضل اللہ بن محمد مصیصی سے سنا؛ انہیں طویل عمر ملی۔ ان سے ابو الطاہر ابن انماطی، ابو الحجاج ابن خلیل، شہاب قوصی، تقی بن ابی الیسر اور ایک جماعت نے روایت کی، اور اجازت سے ابو الغنائم بن علان اور ابو العباس ابن ابی الخیر نے۔',[2,3,4,5]),
]),
('خطابت، تدریس اور وفات',[
 ('وہ ایک طویل مدت تک دمشق کے خطیب رہے، غزالیہ میں درس دیا، اور پاکیزہ اور قابل تعریف طریقے والے تھے۔ ان کی وفات 12 ربیع الاول 598 ہجری میں اکانوے برس کی عمر میں ہوئی۔',[5,6]),
]),
])
