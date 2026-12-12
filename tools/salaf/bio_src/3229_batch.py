#!/usr/bin/env python3
"""Writes bio 3229."""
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
assert len(NS)==2318
NS=NS+[
{'ur':'ابو الفتح عبد الملک بن عبد اللہ بن ابی سہل کروخی ہروی رحمہ اللہ','ar':'الكروخي عبد الملك بن عبد الله بن أبي سهل','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3229,'karukhi',5209,NS[2318]['ur'],NS[2318]['ar'],'',[
('تعارف',[
 ('عبد الملک بن ابی القاسم عبد اللہ بن ابی سہل کروخی ہروی، کنیت ابو الفتح؛ امام ذہبی نے انہیں شیخ، امام اور ثقہ کہا۔ وہ ربیع الاول 462 ہجری میں ہرات میں پیدا ہوئے؛ کروخ ہرات سے ایک دن کے فاصلے پر ہے۔',[0,1,2]),
 ('انہوں نے «جامع ابی عیسیٰ» (ترمذی) قاضی ابو عامر ازدی، احمد بن عبد الصمد غورجی اور عبد العزیز بن محمد ابو نصر تریاقی سے روایت کی؛ اس کا آخری حصہ ابو المظفر عبید اللہ بن علی دہان سے سنا۔ انہوں نے ابو اسماعیل انصاری، محمد بن علی عمیری، حکیم بن احمد اسفرائینی، ابو عطاء ملیحی اور کئی دوسروں سے بھی سنا۔',[3]),
 ('ان سے سمعانی، ابن عساکر، ابن جوزی، دمشق کے خطیب عبد الملک بن یاسین دولعی، زاہر بن رستم، ابو احمد ابن سکینہ، ابن اخضر، ابن طبرزد، ابو الیمن کندی اور بہت سے لوگوں نے روایت کی۔',[4]),
 ('سمعانی نے کہا: وہ نیک، دین دار، خیر والے، اچھی سیرت والے، سچے اور ثقہ بزرگ تھے؛ میں نے ان پر «جامع ترمذی» پڑھی؛ بغداد میں ان پر کئی بار پڑھی گئی؛ انہوں نے اپنے ہاتھ سے اس کا ایک نسخہ لکھ کر وقف کیا۔ جب وہ بیمار ہوئے تو کسی سننے والے نے انہیں کچھ سونا بھیجا، انہوں نے قبول نہ کیا اور کہا: ستر سال کے بعد اور موت کے قریب ہوتے ہوئے میں رسول اللہ صلی اللہ علیہ وسلم کی حدیث پر کچھ لوں! اور حاجت کے باوجود اسے لوٹا دیا۔ پھر وہ مکہ میں مقیم رہے یہاں تک کہ وفات پائی؛ وہ ترمذی کی کتاب اجرت پر نقل کرتے اور اسی سے گزر بسر کرتے تھے۔',[5]),
 ('ابن نقطہ نے کہا: وہ فقر اور ورع کو لازم پکڑے رہے یہاں تک کہ مکہ میں حاجیوں کی روانگی کے تین دن بعد 25 ذی الحجہ کو فوت ہوئے۔ امام ذہبی کے مطابق ان کی وفات 548 ہجری میں ہوئی۔',[6,8]),
]),
])
