#!/usr/bin/env python3
"""Writes bios Umar b. As'ad b. al-Munajja, Ibn Zayna."""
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
assert len(NS)==2337
NS=NS+[
{'ur':'شمس الدین ابو الفتح عمر بن اسعد بن منجا تنوخی معری دمشقی حنبلی رحمہ اللہ','ar':'عمر بن أسعد بن المنجى التنوخي','grp':2},
{'ur':'ابو غانم مہذب بن حسین ابن زینہ اصبہانی رحمہ اللہ','ar':'ابن زينة مهذب بن حسين الأصبهاني','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3248,'umar_asad_munajja',5971,NS[2337]['ur'],NS[2337]['ar'],'',[
('تعارف',[
 ('امام ذہبی نے انہیں قاضی اور امام کہا۔ ان کا نام شمس الدین ابو الفتح عمر بن اسعد بن منجا بن ابی البرکات تنوخی، معری، دمشقی حنبلی تھا؛ وہ بڑے قاضی وجیہ الدین تنوخی کے بیٹے، مسماریہ کے مدرس، اور کچھ مدت حران کے قاضی رہے؛ ان کی پیدائش حران ہی میں ہوئی جب ان کے والد وہاں قاضی تھے۔',[0]),
 ('انہوں نے ابو المعالی ابن صابر، کمال الدین ابن شہرزوری، ابن عصرون، یحییٰ بن بوش اور دوسروں سے سنا۔ ان سے ان کی بیٹی ستّ الوزراء، حافظ زکی برزالی، مجد الدین ابن عدیم، بدر ابن خلال نے، اور حضور کے ذریعے عماد ابن بالسی نے روایت کی۔',[1,2]),
 ('وہ ربیع الآخر 641 ہجری میں چوراسی برس کی عمر میں فوت ہوئے۔',[3]),
]),
])
build(3249,'ibn_zayna',5896,NS[2338]['ur'],NS[2338]['ar'],'',[
('تعارف',[
 ('امام ذہبی نے انہیں حافظ اور اصبہان کے مفید (فائدہ پہنچانے والے) کہا۔ ان کا نام ابو غانم مہذب بن حسین ابن ابی غانم محمد بن حسین بن حسن بن زینہ تھا۔ وہ جوانی کے آخر کی عمر والے، عالم اور محدث تھے۔',[0,1]),
 ('انہوں نے اپنے والد، ابو ثابت، حافظ ابو موسیٰ، ابو الفتح خرقی اور احمد بن ینال سے سنا اور حداد کے شاگردوں سے بہت لیا۔ ان سے برزالی اور دوسروں نے روایت کی؛ انہوں نے 630 ہجری میں قاضی حنبلی کو اجازت دی۔',[2,3,4]),
]),
])
