#!/usr/bin/env python3
"""Writes bio 3225."""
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
assert len(NS)==2314
NS=NS+[
{'ur':'ابو الفتح عبد اللہ بن محمد بن محمد بیضاوی بغدادی حنفی رحمہ اللہ','ar':'البيضاوي أبو الفتح عبد الله بن محمد بن محمد','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3225,'baydawi_abu_fath',5143,NS[2314]['ur'],NS[2314]['ar'],'',[
('تعارف',[
 ('عبد اللہ بن محمد بن محمد بن محمد بیضاوی فارسی، پھر بغدادی، حنفی، کنیت ابو الفتح؛ امام ذہبی نے انہیں امام اور قاضی کہا۔ وہ قاضی القضاۃ ابو القاسم زینبی کے ماں کی جانب سے بھائی تھے۔',[0]),
 ('انہوں نے ابو جعفر ابن المسلمہ، ابو الغنائم ابن المامون، ابو محمد صریفینی اور ایک جماعت سے سنا۔ ان سے سمعانی، ابن عساکر، ابن جوزی، کندی اور دوسروں نے روایت کی۔',[1,2]),
 ('سمعانی نے کہا: وہ نیک بزرگ، متواضع، اپنے فیصلوں میں بھلائی کی جستجو کرنے والے اور ثابت قدم تھے۔ وہ جمادی الاولیٰ کے وسط میں 537 ہجری میں فوت ہوئے۔',[3,4]),
]),
])
