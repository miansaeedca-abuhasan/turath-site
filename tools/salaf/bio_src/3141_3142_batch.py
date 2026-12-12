#!/usr/bin/env python3
"""Writes bios 3141-3142."""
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
assert len(NS)==2230
NS=NS+[
{'ur':'ابو عبد اللہ محمد بن عقیل بن ازہر بلخی رحمہ اللہ','ar':'محمد بن عقيل بن الأزهر البلخي','grp':2},
{'ur':'ابو علی حسین بن محمد بن مصعب مروزی سنجی رحمہ اللہ','ar':'السنجي أبو علي الحسين بن محمد بن مصعب','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3141,'muhammad_aqil_balkhi',3001,NS[2230]['ur'],NS[2230]['ar'],'',[
('تعارف',[
 ('محمد بن عقیل بن ازہر بن عقیل بلخی، کنیت ابو عبد اللہ؛ امام ذہبی نے انہیں حافظ، امام، ثقہ اور یکتا کہا۔ وہ بلخ کے محدث تھے اور «المسند الکبیر»، «التاریخ» اور «الابواب» کے مصنف تھے۔ امام ذہبی کہتے ہیں کہ وہ حدیث کے ظروف میں سے تھے، اور ان کے حالات ہم تک جیسے چاہیے تھے ویسے نہیں پہنچے۔',[0,3,4]),
]),
('اساتذہ اور شاگرد',[
 ('انہوں نے خراسان اور عراق میں علی بن خشرم، حم بن نوح، عباد بن ولید غبری، علی بن اشکاب، محمد بن فضل اور ان کے ہم طبقہ علماء سے سنا۔ ان سے محمد بن عبد اللہ ہندوانی، عبد الرحمٰن بن ابی شریح اور ان علاقوں کے علماء کی ایک جماعت نے روایت کی۔',[1,2]),
]),
('وفات',[
 ('وہ شوال 316 ہجری میں فوت ہوئے، اس وقت ان کی عمر اسی سال کے لگ بھگ تھی۔',[5]),
]),
])
build(3142,'sinji_husayn_musab',3000,NS[2231]['ur'],NS[2231]['ar'],'',[
('تعارف',[
 ('حسین بن محمد بن مصعب بن رزیق، کنیت ابو علی، مروزی، سنجی؛ امام ذہبی نے انہیں امام اور حافظ کبیر کہا۔',[0]),
]),
('اساتذہ، کثرتِ حدیث اور شاگرد',[
 ('انہوں نے علی بن خشرم، یحییٰ بن حکیم مقوم، ابو سعید اشج، محمد بن ولید بسری، یونس بن عبد الاعلیٰ، ربیع، محمد بن عبد اللہ بن قہزاذ اور ان کے ہم طبقہ علماء سے بہت حدیث روایت کی، یہاں تک کہ کہا گیا کہ خراسان میں ان سے زیادہ حدیث رکھنے والا کوئی نہ تھا؛ یہ بات ابن ماکولا نے کہی۔ ان سے ابو حاتم بستی نے اپنی کتابوں میں، زاہر بن احمد سرخسی، ابو حامد احمد بن عبد اللہ نعیمی اور ایک جماعت نے روایت کی۔',[1,2,5]),
]),
('آخری عمر اور وفات',[
 ('آخر عمر میں ان کی بینائی چلی گئی۔ وہ اہل الرائے کو شاید ہی حدیث سناتے، اس لیے کہ وہ حدیث سنتے ہیں اور پھر اسے چھوڑ کر قیاس کی طرف چلے جاتے ہیں۔ ان کی وفات 315 ہجری میں ہوئی، اور ایک قول میں رجب 316 ہجری میں۔',[3,4,6,10]),
]),
])
