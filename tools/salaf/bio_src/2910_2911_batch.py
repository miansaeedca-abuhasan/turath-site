#!/usr/bin/env python3
"""Writes bio 2910-2911."""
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
assert len(NS)==1999
NS=NS+[
{'ur':'ابو ہریرہ واثلہ بن اسقع، ہمذانی موذن رحمہ اللہ','ar':'أبو هريرة واثلة بن الأسقع الهمذاني المؤذن','grp':2},
{'ur':'ابو مسلم ہشام بن عبد الرحیم، ابن الاخوۃ بغدادی اصبہانی رحمہ اللہ','ar':'ابن الإخوة هشام بن عبد الرحيم بن أحمد البغدادي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(2910,'wathila_muadhdhin',5645,NS[1999]['ur'],NS[1999]['ar'],'',[
('تعارف',[
 ('ابو ہریرہ واثلہ بن اسقع ہمذانی موذن؛ امام ذہبی نے انہیں نیک آدمی (رجل صالح) کہا اور بتایا کہ وہ ابو العلاء عطار کے ساتھیوں میں سے تھے۔ انہوں نے ہبۃ اللہ ابن اخت الطویل، ارموی اور ابن ناصر سے سنا۔ ان کی وفات کرج میں شوال 605 ہجری میں ہوئی۔',[0,1,2]),
]),
])
build(2911,'ibn_ikhwa',5646,NS[2000]['ur'],NS[2000]['ar'],'',[
('تعارف',[
 ('ہشام بن محدث عبد الرحیم بن احمد، ابن الاخوۃ بغدادی، پھر اصبہانی، ابو مسلم؛ امام ذہبی نے انہیں شیخ، عالم اور مسند کہا۔ ان کی ولادت 527 ہجری میں ہوئی اور وہ اناسی برس جیے۔',[0,1,6]),
]),
('اساتذہ اور شاگرد',[
 ('ان کے والد ابو الفضل بچپن ہی میں انہیں لے کر نکلے اور انہیں محمد بن علی بن ابی ذر صالحانی، زاہر شحامی، سعید بن ابی الرجاء، حسین خلال اور محمد بن ابراہیم بن سعدویہ سے حاضر ہو کر سنوایا۔ انہوں نے غانم بن خالد اور ایک جماعت سے سنا، ہمذان میں ابو بکر ہبۃ اللہ بن فرج اور نصر بن مظفر سے، اور بغداد میں قاضی ارموی اور ہبۃ اللہ حاسب سے۔',[2,3,4]),
 ('ان سے ابن نقطہ، ضیاء مقدسی، ابن خلیل، تقی ابن العز اور ایک جماعت نے روایت کی، اور اجازت سے ابن ابی عمر، ابن درجی، کمال عبد الرحیم، فخر علی اور کئی لوگوں نے۔ ان کے سماعات میں «مسند ابی یعلیٰ»، «مسند عدنی» اور «مسند رویانی» تھے، اگرچہ ان میں سے اکثر پر ان کا سماع حاضر ہو کر تھا۔ امام ذہبی نے کہا: وہ اپنی ذات میں ثقہ تھے۔',[5,7]),
]),
('وفات',[
 ('وہ جمادی الآخرہ 606 ہجری میں فوت ہوئے۔',[8]),
]),
])
