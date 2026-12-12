#!/usr/bin/env python3
"""Writes bio 3009."""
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
assert len(NS)==2098
NS=NS+[
{'ur':'ابو الغنائم مسلم بن احمد، مازنی دمشقی، خطیب کتان، مسند رحمہ اللہ','ar':'المازني أبو الغنائم المسلم بن أحمد بن علي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3009,'mazini_khatib',5891,NS[2098]['ur'],NS[2098]['ar'],'',[
('تعارف',[
 ('مسلم بن احمد بن علی بن احمد مازنی، نصیبی، پھر دمشقی، ابو الغنائم، جو اپنے وقت میں «خطیب الکتان» کے نام سے جانے جاتے تھے؛ امام ذہبی نے انہیں شیخ، مسند اور معمر کہا۔ ان کی ولادت 538 ہجری میں ہوئی۔',[0,1]),
]),
('علم اور وفات',[
 ('انہوں نے عبد الرحمٰن بن ابی الحسن دارانی، صائن ہبۃ اللہ اور ان کے بھائی حافظ ابو القاسم سے سنا، اور سکندریہ میں ابو طاہر سلفی سے سنا، جیسا کہ ذکر کیا گیا۔ ان سے برزالی، ضیاء، قوصی، ابو المظفر ابن نابلسی، ابو حامد ابن صابونی، ابو الفضل ابن عساکر، خضر بن عبدان، محمد بن یوسف ذہبی، فاطمہ بنت سلیمان اور علی بن ہارون وغیرہ نے روایت کی؛ اور قاضی حنبلی، فخر ابن عساکر اور ابو نصر ابن شیرازی نے اجازت سے۔',[2,3,4,5]),
 ('ہمیں یہ بات پہنچی کہ وہ محصول کے محکمے میں خدمت کرتے تھے، پھر اسے چھوڑ دیا، ان کا حال اچھا ہو گیا، وہ گھر اور جامع مسجد کے ہو کر رہ گئے، اپنی ملکیت بیچ دی اور محتاج ہو گئے۔ انہوں نے بہت حدیثیں بیان کیں، 548 ہجری میں سماع کیا اور اس میں اکیلے رہ گئے۔ وہ 28 ربیع الاول 631 ہجری کو فوت ہوئے۔',[6,7,8,9]),
]),
])
