#!/usr/bin/env python3
"""Writes bios 3299-3300."""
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
assert len(NS)==2388
NS=NS+[
{'ur':'ابو الحسن علی بن احمد ابن حنین کنانی قرطبی مالکی رحمہ اللہ','ar':'ابن حنين أبو الحسن علي بن أحمد الكناني القرطبي','grp':2},
{'ur':'ابو الفضل عبد الرحمٰن بن عبد الوہاب ابن المعزم ہمذانی فقیہ رحمہ اللہ','ar':'ابن المعزم أبو الفضل عبد الرحمن بن عبد الوهاب الهمذاني','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3299,'ibn_hunayn',5413,NS[2388]['ur'],NS[2388]['ar'],'',[
('تعارف',[
 ('امام ذہبی نے انہیں امام کبیر اور مغرب کے مسند کہا۔ ان کا نام ابو الحسن علی بن احمد بن حنین کنانی، قرطبی، مالکی، مقرئ تھا؛ وہ فاس شہر میں آ کر رہے۔ ان کی پیدائش 476 ہجری میں ہوئی۔',[0,1]),
 ('انہوں نے ابو الحسن عبسی (ابو العباس بن نفیس کے شاگرد) پر مختلف روایات کے ساتھ قرآن پڑھا اور ان کے شاگردوں میں آخری رہے؛ «الموطأ» محمد بن فرج طلاعی سے سنی؛ خازم بن محمد اور ابو الحسن بن شفیع سے بھی روایت کی؛ جیان میں ابو عامر محمد بن حبیب پر پڑھا؛ اور 500 ہجری میں حج کیا۔',[2,3,4,5,6]),
 ('ابّار نے اپنی «تاریخ» میں لکھا کہ وہ ابو حامد غزالی سے ملے، ان کی صحبت اختیار کی اور ان سے «موطأ یحییٰ بن بکیر» کا بہت سا حصہ سنا، اور بیت المقدس میں نو مہینے قرآن پڑھاتے رہے۔ انہیں لمبی عمر ملی اور وہ قراءت پڑھانے کی مسند پر بیٹھے۔ ان سے ہمارے شیوخ میں سے ابو القاسم بن بقی اور ابو زکریا تادلی نے روایت کی؛ امام ذہبی نے لکھا کہ قوص میں محمد بن عبد الحمید ہسکوری نے ان سے «الموطأ» یا اس کا کچھ حصہ روایت کیا۔',[7,8,9,10]),
]),
])
build(3300,'ibn_muazzim',5678,NS[2389]['ur'],NS[2389]['ar'],'',[
('تعارف',[
 ('امام ذہبی نے انہیں فقیہ کہا۔ ان کا نام ابو الفضل عبد الرحمٰن بن عبد الوہاب بن ابی زید بن المعزم ہمذانی تھا۔ انہوں نے ابو جعفر محمد بن ابی علی، بدیع احمد بن سعد عجلی، ہبۃ اللہ ابن اخت الطویل اور دوسروں سے سنا اور عجلی سے روایت میں اکیلے رہ گئے۔',[0,1]),
 ('ان سے ابن نقطہ، رفیع ہمذانی، شرف مرسی، صدر بکری اور دوسروں نے روایت کی۔ وہ «ثمانِ» (آٹھ) اور چھ سو کے سال یعنی 608 ہجری میں فوت ہوئے۔',[2,3]),
]),
])
