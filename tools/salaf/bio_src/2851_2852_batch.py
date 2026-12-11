#!/usr/bin/env python3
"""Writes bio 2851-2852."""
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
assert len(NS)==1940
NS=NS+[
{'ur':'ابو عبد اللہ محمد بن عبد الرحمٰن، قاضی اسکندریہ حضرمی رحمہ اللہ','ar':'الحضرمي محمد بن عبد الرحمن بن محمد قاضي الإسكندرية','grp':2},
{'ur':'ابو الفضل احمد بن عبد الرحمٰن حضرمی مالکی رحمہ اللہ','ar':'أبو الفضل أحمد بن عبد الرحمن الحضرمي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(2851,'hadrami_qadi',5507,NS[1940]['ur'],NS[1940]['ar'],'',[
('تعارف',[
 ('ابو عبد اللہ محمد بن عبد الرحمٰن بن محمد بن منصور بن محمد بن فضل حضرمی، علائی (علاء بن حضرمی رضی اللہ عنہ، صحابی رسول اللہ صلی اللہ علیہ وسلم کی طرف نسبت سے)، صقلی، پھر اسکندرانی، مالکی، فقیہ، اسکندریہ کے قاضی۔ ان کی ولادت 514 ہجری میں ہوئی۔',[0,1]),
]),
('اساتذہ اور شاگرد',[
 ('انہوں نے ابو عبد اللہ رازی سے کئی اجزاء سنے۔ ان سے حافظ ابن مفضل، حافظ عبد الغنی، ابن رواج، عبد الرحمٰن بن علاس قصديری، علی بن عمر بن رکاب اور دوسروں نے روایت کی۔ ان کی وفات 589 ہجری میں ہوئی۔',[2,3,4]),
]),
])
build(2852,'hadrami_ahmad',5508,NS[1941]['ur'],NS[1941]['ar'],'',[
('تعارف',[
 ('ابو الفضل احمد بن عبد الرحمٰن حضرمی، مالکی؛ امام ذہبی نے انہیں امام، فقیہ اور بڑے فقہاء میں سے کہا۔ ان کی ولادت 522 ہجری کے آغاز میں ہوئی، جیسا کہ انہوں نے خود بتایا۔',[0,2]),
]),
('اساتذہ اور شاگرد',[
 ('انہوں نے ابو عبد اللہ رازی، ابو الولید بن خیرہ، یوسف بن محمد اموی اور ابو عبد اللہ بن رفاعہ سے روایت لی، اور درس دیا۔ ان سے ایک جماعت نے روایت کی، اور وہ سب سے پرانے شیخ تھے جن سے تقی ابن انماطی ملے۔',[1,2,3]),
]),
('خاندان اور وفات',[
 ('ان کے والد ابو القاسم ان آخری لوگوں میں سے تھے جنہوں نے حبال سے اجازت کے ساتھ حدیث بیان کی، اور ان کے دادا سلفی کے شیوخ میں سے تھے؛ سو یہ علم اور روایت کا گھرانہ تھا۔ احمد کی وفات 585 ہجری میں ہوئی۔',[5,6,4]),
]),
])
