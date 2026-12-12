#!/usr/bin/env python3
"""Writes bio 3050-3051."""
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
assert len(NS)==2139
NS=NS+[
{'ur':'زکی الدین ابو اسحاق ابراہیم بن برکات، ابن خشوعی دمشقی رحمہ اللہ','ar':'ابن الخشوعي إبراهيم بن بركات بن إبراهيم','grp':2},
{'ur':'ابو الحسن سہل بن محمد، ابن سہل ازدی غرناطی، عالم رحمہ اللہ','ar':'ابن سهل سهل بن محمد بن سهل الأزدي الغرناطي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3050,'ibn_khushuii',5990,NS[2139]['ur'],NS[2139]['ar'],'',[
('تعارف',[
 ('ابراہیم ابن ابی طاہر برکات بن ابراہیم بن طاہر خشوعی دمشقی، زکی الدین، ابو اسحاق؛ امام ذہبی نے انہیں شیخ کہا۔ ان کی ولادت 558 ہجری میں ہوئی۔ وہ ابو المکارم بن ہلال کے شاگردوں میں سے آخری باقی رہنے والے تھے۔',[0,1,2]),
]),
('علم، شاگرد اور وفات',[
 ('انہوں نے ابن عساکر، ابو الفہم بن ابی العجائز، ابو المعالی بن صابر اور بہت سوں سے سنا۔ زکی الدین برزالی نے ان کی ایک «مشیخہ» چنی۔',[3,4]),
 ('ان سے حافظ ضیاء نے روایت کی اور کہا: میں نے ان میں خیر ہی جانی؛ اور ابن حلوانیہ، شیخ تاج الدین عبد الرحمٰن، محمد بن محمد کنجی، ابو علی ابن خلال، ابو الفضل ذہبی، فخر ابن عساکر، یوسف بن عبادہ بقلی، علی بن احمد بن بقال اور دوسروں نے روایت کی۔ ان کے کئی بھائی تھے۔ وہ رجب 640 ہجری میں فوت ہوئے۔',[5,6]),
]),
])
build(3051,'ibn_sahl_gharnati',5991,NS[2140]['ur'],NS[2140]['ar'],'',[
('تعارف',[
 ('سہل بن محمد بن سہل بن محمد بن مالک ازدی، غرناطی، ابو الحسن؛ امام ذہبی نے انہیں علامہ کہا۔ انہوں نے اپنے ماموں ابو عبد اللہ بن عروس، اپنی والدہ کے ماموں یحییٰ بن عروس، ابن کوثر، ابو القاسم بن حبیش، ابن الجد اور دوسروں سے سنا۔',[0,1]),
]),
('اوصاف اور وفات',[
 ('ابّار نے کہا: وہ جلیل القدر علماء اور فصیح بلیغ خطیب اماموں میں سے تھے، کئی علوم میں مہارت رکھتے تھے، معزز سردار اور سخی تھے۔ انہیں آزمائش میں ڈالا گیا اور مرسیہ جلا وطن کیا گیا، وہاں ایک مدت رہے یہاں تک کہ بادشاہ ابن ہود ہلاک ہوا تو انہیں اپنے شہر لوٹنے کی اجازت ملی۔',[2]),
 ('وہ 640 ہجری میں اکیاسی سال کی عمر میں فوت ہوئے۔ ان کے بارے میں اشعار کہے گئے، اور ان کا اپنا ایک شعر بھی نقل ہوا ہے۔',[3,4,7]),
]),
])
