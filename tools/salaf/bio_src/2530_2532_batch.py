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
assert len(NS) in (1619,1622)
NS=NS[:1619]+[
{'ur':'ابو نصر محمد بن ہبۃ اللہ بندنیجی شافعی نابینا رحمہ اللہ','ar':'البندنيجي أبو نصر محمد بن هبة الله بن ثابت','grp':2},
{'ur':'ابو منصور سعد بن علی عجلی ہمدانی شافعی رحمہ اللہ','ar':'العجلي أبو منصور سعد بن علي بن حسن','grp':2},
{'ur':'ابو تراب عبد الخالق بن محمد، ابن الابرص بغدادی رحمہ اللہ','ar':'ابن الأبرص عبد الخالق بن محمد بن خلف البغدادي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)

build(2530,'bandaniji',4769,NS[1619]['ur'],NS[1619]['ar'],'',[
('تعارف',[
 ('ابو نصر محمد بن ہبۃ اللہ بن ثابت شافعی، نابینا، ابو اسحاق شیرازی کے شاگرد؛ امام ذہبی نے انہیں علامہ اور مفتی کہا۔ انہوں نے اپنے شیخ کی زندگی میں تدریس کی، پھر مجاور ہو گئے۔ انہوں نے ابو اسحاق برمکی سے روایت کی، اور ان سے ابو سعد بغدادی، اسماعیل تیمی اور عبد الخالق یوسفی نے روایت کی۔',[0,1,2,3]),
 ('وہ بہت عبادت کرنے والے، عمرے کرنے والے اور کثرت سے تلاوت کرنے والے تھے؛ انہوں نے 88 سال عمر پائی اور 495 ہجری میں فوت ہوئے۔',[4,5]),
]),
])
build(2531,'ajli_saad',4770,NS[1620]['ur'],NS[1620]['ar'],'',[
('تعارف',[
 ('ابو منصور سعد بن علی بن حسن عجلی، اسد آبادی، پھر ہمدانی، شافعی؛ امام ذہبی نے انہیں ہمدان کا مفتی، وہاں کا عالم اور امام کہا۔ انہوں نے ابو اسحاق برمکی، کریمہ مروزیہ اور ایک جماعت سے سنا؛ ان سے ان کے بیٹے ابو علی احمد، اسماعیل بن محمد تیمی اور اجازت کے ساتھ ابو طاہر سلفی نے روایت کی۔',[0,2,3]),
]),
('علماء کے اقوال',[
 ('سمعانی نے کہا: ثقہ، مفتی، مناظر، علم و عمل میں بہت آگے تھے۔ ان کے مطابق وہ ذی القعدہ 494 ہجری میں فوت ہوئے۔',[1,4]),
]),
])
build(2532,'ibn_abras',4771,NS[1621]['ur'],NS[1621]['ar'],'',[
('تعارف',[
 ('ابو تراب عبد الخالق بن محمد بن خلف بغدادی، ابن الابرص، مؤدب؛ امام ذہبی نے انہیں شیخ، صالح اور معمر کہا۔ انہوں نے حافظ ہبۃ اللہ بن حسن (لالکائی) اور ابو القاسم حرفی سے سنا؛ ان سے اسماعیل بن سمرقندی، عبد الوہاب انماطی، ابو طاہر سلفی اور دوسروں نے روایت کی۔',[0,1,2]),
]),
('وفات',[
 ('وہ رمضان 494 ہجری میں فوت ہوئے۔',[3]),
]),
])
