#!/usr/bin/env python3
"""Writes bios 3214."""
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
assert len(NS)==2303
NS=NS+[
{'ur':'ابو محمد حسن بن احمد بن محمد سمرقندی، قوام السنہ رحمہ اللہ','ar':'السمرقندي أبو محمد الحسن بن أحمد بن محمد','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3214,'hasan_samarqandi',4777,NS[2303]['ur'],NS[2303]['ar'],'',[
('تعارف',[
 ('حسن بن احمد بن محمد بن قاسم بن جعفر سمرقندی، کنیت ابو محمد؛ امام ذہبی نے انہیں امام، حافظ اور رحلہ کرنے والا کہا۔ ان کی ولادت 409 ہجری میں ہوئی۔ وہ حافظ جعفر بن محمد مستغفری کے ساتھ رہے، ان سے تربیت پائی اور ان سے بہت روایت کی؛ نیشاپور میں مقیم ہوئے۔',[0,1,2,7]),
 ('انہوں نے عبد الصمد عاصمی، حمزہ بن محمد جعفری، ابو حفص بن مسرور، ابو عثمان صابونی، ابو سعد کنجروذی اور ان جیسوں سے سنا؛ ان کے سب سے بڑے شیخ منصور کاغدی تھے۔ وہ عراق نہ گئے، اور انہوں نے جمع و تصنیف کی۔ ان سے اسماعیل بن محمد تیمی، وجیہ شحامی، ابو الاسعد بن قشیری، محمد بن جامع اور جنید قاینی وغیرہ نے روایت کی۔',[3,4]),
]),
('ثناء اور وفات',[
 ('سمعانی نے اسماعیل حافظ سے ان کے بارے میں پوچھا تو انہوں نے کہا: امام، حافظ؛ انہوں نے سنا، جمع کیا اور تصنیف کی۔ عمر بن محمد نسفی نے «القند» میں لکھا کہ وہ امام، حافظ اور «قوام السنۃ» تھے، اپنے فن میں مشرق و مغرب میں ان کے زمانے میں ان جیسا کوئی نہ تھا؛ ان کی کتاب «بحر الاسانید فی صحاح المسانید» ہے جس میں انہوں نے ایک لاکھ حدیثیں جمع کیں، ترتیب اور تہذیب دی، اور وہ آٹھ سو اجزاء میں ہے۔ عبد الغافر نے «السیاق» میں کہا کہ وہ حفظ میں بے مثال تھے۔',[5,6,7]),
 ('وہ ذو القعدہ 491 ہجری میں اسّی سے کچھ اوپر برس کی عمر میں فوت ہوئے۔',[7]),
]),
])
