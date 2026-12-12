#!/usr/bin/env python3
"""Writes bios 3135-3136."""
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
assert len(NS)==2224
NS=NS+[
{'ur':'ابو محمد عبد الرحمٰن بن عبید اللہ بن عبد العزیز ہاشمی عباسی حلبی رحمہ اللہ','ar':'عبد الرحمن بن عبيد الله بن عبد العزيز الهاشمي العباسي الحلبي','grp':2},
{'ur':'ابو عبد الرحمٰن مؤمل بن اہاب ربعی کوفی رملی رحمہ اللہ','ar':'مؤمل بن إهاب بن عبد العزيز الربعي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3135,'abdurrahman_ubaydullah_halabi',2202,NS[2224]['ur'],NS[2224]['ar'],'',[
('تعارف',[
 ('عبد الرحمٰن بن عبید اللہ بن عبد العزیز بن فضل ہاشمی، عباسی، حلبی؛ امام ذہبی نے انہیں محدث، سچے اور عادل کہا۔ وہ «امام صغیر» (عبد العزیز) کے بھتیجے تھے؛ ان کی کنیت ابو محمد، اور ایک قول میں ابو القاسم ہے۔',[0,4]),
]),
('اساتذہ اور شاگرد',[
 ('انہوں نے اپنے چچا سے، اور ابراہیم بن سعید جوہری، محمد بن قدامہ مصیصی، برکہ بن محمد حلبی، حاجب بن سلیمان، احمد بن حرب طائی اور دوسروں سے روایت کی۔ ان سے ابو احمد بن عدی، ابو بکر محمد بن سلیمان ربعی، ابو بکر بن مقرئ، قاضی علی بن محمد بن اسحاق حلبی اور دوسروں نے روایت کی۔ ابن عساکر نے ان کا ذکر کیا اور بتایا کہ انہوں نے دمشق میں حدیث بیان کی۔',[1,2,3,6]),
]),
('وفات',[
 ('امام ذہبی کہتے ہیں کہ وہ 310 ہجری کے بعد تک زندہ رہے، اور میں ان میں کوئی حرج نہیں سمجھتا۔',[5]),
]),
])
build(3136,'muammal_ihab',2314,NS[2225]['ur'],NS[2225]['ar'],'',[
('تعارف',[
 ('مؤمل بن اہاب بن عبد العزیز، کنیت ابو عبد الرحمٰن، ربعی، کوفی، پھر رملی؛ امام ذہبی نے انہیں امام، حافظ اور صدوق کہا۔ ان کی ولادت 180 ہجری کے آس پاس یا اس سے پہلے ہوئی، اور وہ علماء محدثین میں سے تھے۔',[0,2,4]),
]),
('اساتذہ، شاگرد اور سفر',[
 ('انہوں نے ضمرہ بن ربیعہ، یزید بن ہارون، ایوب بن سوید، سیار بن حاتم زاہد، مالک بن سعیر، یحییٰ بن آدم، عبد الرزاق بن ہمام اور ان کے ہم طبقہ علماء سے سنا۔ ان سے ابو داؤد، نسائی، سعید بن ہاشم طبرانی، ابن جوصا، محمد بن تمام بہرانی، احمد بن عبد اللہ بن ہلال اور بہت سوں نے روایت کی۔ جوانی میں بھی اور بڑھاپے میں بھی انہوں نے لمبا سفر کیا اور بغداد، دمشق، حلب، حمص اور رملہ میں حدیث بیان کی۔',[3,5,6]),
]),
('وفات',[
 ('ان کی وفات رجب 254 ہجری میں ہوئی۔ رملہ میں ان کی قید کی ایک حکایت منقول ہے جسے امام ذہبی نے «منکر» کہا ہے، اس لیے ہم اسے نقل نہیں کرتے۔',[16,15]),
]),
])
