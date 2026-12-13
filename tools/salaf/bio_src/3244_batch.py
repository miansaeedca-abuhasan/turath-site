#!/usr/bin/env python3
"""Writes bio Ibn Wajib."""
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
assert len(NS)==2333
NS=NS+[
{'ur':'ابو الخطاب احمد بن محمد ابن واجب قیسی اندلسی بلنسی مالکی رحمہ اللہ','ar':'ابن واجب أحمد بن محمد القيسي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3244,'ibn_wajib',5695,NS[2333]['ur'],NS[2333]['ar'],'',[
('تعارف',[
 ('امام ذہبی نے انہیں شیخ، امام، عالم، پختہ محدث، قدوہ اور شیخ الاسلام کہا۔ ان کا نام ابو الخطاب احمد بن محمد بن امام ابو حفص عمر بن محمد بن واجب قیسی اندلسی بلنسی مالکی تھا؛ وہ 537 ہجری میں پیدا ہوئے۔',[0,1]),
 ('انہیں قاضی ابو بکر ابن عربی اور حافظ یوسف ابن دباغ نے اجازت دی؛ انہوں نے ابو مروان بن قزمان سے سنا، اور اپنے دادا، ابو الحسن بن ہذیل (جن پر انہوں نے قرآن بھی پڑھا)، ابو الحسن بن نعمہ، ابو عبد اللہ بن سعادہ، ابو عبد اللہ بن فرس، ابو بکر عبد الرحمٰن بن ابی لیلیٰ، ابن بشکوال، ابن زرقون اور دوسروں سے بہت لیا۔',[2]),
 ('انہوں نے اپنی فہرست میں لکھا کہ میں نے «التیسیر» پڑھی؛ ابو الحسن بن ہذیل پر «ایجاز البیان»، «التلخیص»، «المحتوی» اور دانی کی قراءات کی کئی کتابیں پڑھیں، اور ان پر «جامع البیان» اور «طبقات القراء» سنی۔',[3,4]),
 ('حافظ ابن ابار نے کہا: وہ مشرقی اندلس میں روایت کے علم بردار تھے؛ پختہ اور محتاط، دنیا سے بے نیاز، بلند اسناد والے، پرہیز گار اور عبادت گزار؛ نصیحتوں پر ان پر خشیت چھا جاتی؛ حدیث کے فن، اس کے رجال کے ذکر اور اس کی اشاعت کی حفاظت میں پوری توجہ رکھتے تھے؛ لوگ ان کی طرف سفر کر کے آتے تھے؛ وہ بلنسیہ اور شاطبہ کے قاضی بھی بنے اور حدیث کی کتابیں اور اجزا بہت جمع کیں؛ میری زیادہ تر قدیم روایت انہی سے ہے۔',[5]),
 ('وہ 6 رجب 614 ہجری کو مراکش میں فوت ہوئے؛ وہاں وہ بیت المال سے رکے ہوئے وظیفے کے لیے گئے تھے۔ امام ذہبی نے کہا: وہ اسّی سے اوپر کے سال میں تھے؛ ان سے محمد بن محمد بن مشلیون، محمد بن جوبر، ابن عمیرہ مخزومی اور ابن مسدی نے بہت روایت کی۔',[5,6]),
]),
])
