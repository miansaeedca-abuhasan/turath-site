#!/usr/bin/env python3
"""Writes bio 3083."""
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
assert len(NS)==2172
NS=NS+[
{'ur':'ابو الحسن علی بن عبد اللہ، ابن قطرال انصاری قرطبی مالکی، قاضی رحمہ اللہ','ar':'ابن قطرال علي بن عبد الله بن محمد الأنصاري القرطبي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3083,'ibn_qutral',6124,NS[2172]['ur'],NS[2172]['ar'],'',[
('تعارف',[
 ('علی بن عبد اللہ بن محمد بن یوسف بن یوسف انصاری، قرطبی، مالکی، کنیت ابو الحسن، «ابن قطرال»؛ امام ذہبی نے انہیں قاضی، علامہ اور قدوہ کہا۔ ان کی ولادت 563 ہجری میں ہوئی۔',[0,1]),
]),
('اساتذہ اور مناصب',[
 ('انہوں نے ابو القاسم ابن شراط، ابو العباس بن مضاء (جن سے اصول فقہ لی)، ابو خالد بن رفاعہ، ابو الحسن بن کوثر، ابن فخار اور عبد الحق بن بونہ سے سنا (جن سے «المنکب» میں ملے)۔ قراءت نافع اور نحو ابو جعفر بن یحییٰ سے لی۔ سبتہ میں ابو محمد بن عبید اللہ سے سنا اور ابو بکر ابن جد اور دوسرے بڑوں نے انہیں اجازت دی۔',[2,3,4]),
 ('انہوں نے «اُبّذہ» کی قضا سنبھالی؛ 609 ہجری میں جب دشمن نے اسے لیا تو انہیں قید کر لیا، پھر وہ چھوٹ گئے۔ پھر شاطبہ، شریش، قرطبہ کی قضا سنبھالی، پھر شاطبہ کی قضا اور خطابت دوبارہ، پھر سبتہ اور پھر فاس کی قضا۔ وہ علم اور عمل میں کمال والے لوگوں میں سے تھے، کئی فنون میں شریک اور بلاغت میں ممتاز۔',[5]),
]),
('وفات',[
 ('ابن ابار نے کہا: میں نے ان سے شاطبہ میں لیا۔ انہوں نے ان کی وفات کی تاریخ مراکش میں ربیع الاول 651 ہجری لکھی۔ وہ اٹھاسی برس جیے اور اپنے زمانے کے نمایاں اعلام میں سے تھے۔',[6,7]),
]),
])
