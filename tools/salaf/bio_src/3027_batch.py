#!/usr/bin/env python3
"""Writes bio 3027."""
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
assert len(NS)==2116
NS=NS+[
{'ur':'ابو موسیٰ عیسیٰ بن سلیمان، رعینی اندلسی رندی، محدث رحمہ اللہ','ar':'الرعيني عيسى بن سليمان الأندلسي الرندي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3027,'ruayni',5928,NS[2116]['ur'],NS[2116]['ar'],'',[
('تعارف',[
 ('عیسیٰ بن سلیمان رعینی، اندلسی، رندی، ابو موسیٰ؛ امام ذہبی نے انہیں امام، محدث، متقن اور علم کے لیے سفر کرنے والا کہا۔',[0]),
]),
('علم اور وفات',[
 ('انہوں نے مالقہ میں ابو محمد قرطبی اور ابو العباس ابن جیار سے سنا، اور اصطبہ میں ابراہیم بن علی خولانی سے۔ پھر حج کیا اور دمشق میں ابو محمد ابن بن، ابو القاسم ابن صصری اور اس طبقے کے لوگوں سے بہت لیا۔ مکہ میں یونس قصار ہاشمی سے لیا اور ان علاقوں میں بیس سے زائد برس رہے۔',[1,2,8]),
 ('ابّار نے ان کا ذکر کیا اور کہا: وہ ضبط اور اتقان والے تھے، بہت لکھا، پھر سینے میں آزمائش آئی جب دشمن نے انہیں قید کیا اور ان کا زیادہ تر لایا ہوا ذخیرہ جاتا رہا؛ پھر وہ مالقہ کے خطیب بنے اور مجھے اپنی مرویات کی اجازت دی۔ ان کے رفیق عمر بن حاجب نے کہا: وہ حافظ، متقن، ادیب، شریف، سنجیدہ، باوقار اور پاکیزہ تھے۔ حافظ ضیاء نے کہا: طلبہ میں ان جیسا کوئی نہیں۔ زکی برزالی نے کہا: ثقہ ہیں، ثبت ہیں، انہوں نے ہمیں اپنے حافظے سے «موطا» کی ایک حدیث سنائی۔ ابن مسدی نے کہا: وہ ضابط، پرکھنے والے اور رجال کے عارف تھے؛ انہوں نے اپنا «معجم» اور صحابہ کے بارے میں ایک کتاب لکھی، اور ان سے سبتہ میں ابن فرتون اور ابو عبد اللہ طنجالی نے لیا۔',[3,5,6,7,8]),
 ('وہ ربیع الاول 632 ہجری میں فوت ہوئے اور ان کی عمر اکیاون برس تھی۔',[4]),
]),
])
