#!/usr/bin/env python3
"""Writes bio 3045."""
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
assert len(NS)==2134
NS=NS+[{'ur':'ابو الکرم محمد بن عبد الواحد، ابن شفنین عباسی بغدادی، مسند رحمہ اللہ','ar':'ابن شفنين محمد بن عبد الواحد القرشي العباسي','grp':2}]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3045,'ibn_shufnin',5975,NS[2134]['ur'],NS[2134]['ar'],'',[
('تعارف',[
 ('محمد بن عبد الواحد بن احمد قرشی، عباسی، متوکلی، بغدادی، شریف اجل، مسند، ابو الکرم، جو ابن شفنین کے نام سے مشہور ہیں؛ شفنین ان کے جدّ عبید اللہ کا لقب تھا۔ ان کا نسب خلیفہ متوکل علی اللہ جعفر بن معتصم تک پہنچتا ہے۔ ان کی ولادت 549 ہجری میں ہوئی۔',[0,1]),
]),
('علم، اوصاف اور وفات',[
 ('انہیں ابو بکر ابن زاغونی، نصر بن نصر واعظ، ابو الوقت سجزی، محمد بن عبید اللہ رطبی، ابو جعفر عباسی اور محمد بن احمد بن تریکی نے اجازت دی۔ انہوں نے اپنے چچا ابو تمام عبد الکریم بن احمد اور یحییٰ بن سدنک سے سنا۔ وہ معزز سردار، فاضل اور اچھے طریقے والے تھے؛ ابن نجار اور دوسروں نے ان کی تعریف کی۔',[2,3,4]),
 ('ان سے مجد الدین ابن عدیم اور جمال الدین شریشی اور ایک جماعت نے روایت کی؛ اور اجازت سے عماد ابن بالسی، مطعّم، ابن سعد، محمد بن احمد نجدی، زینب بنت عبد اللہ ابن رضی، ابن شحنہ اور ایک جماعت نے۔ وہ 4 رجب 640 ہجری کو فوت ہوئے۔',[5,6,7]),
]),
])
