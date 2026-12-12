#!/usr/bin/env python3
"""Writes bio 2996-2997."""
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
assert len(NS)==2085
NS=NS+[
{'ur':'ابو نصر المہذب بن علی، ابن قنیدہ ازجی بغدادی، مقرئ رحمہ اللہ','ar':'ابن قنيدة المهذب بن علي الأزجي','grp':2},
{'ur':'ابو المیمون عبد الوہاب بن عتیق، ابن وردان مصری مالکی، مقرئ رحمہ اللہ','ar':'ابن وردان عبد الوهاب بن عتيق العامري','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(2996,'ibn_qunayda',5852,NS[2085]['ur'],NS[2085]['ar'],'',[
('تعارف',[
 ('المہذب بن علی بن ہبۃ اللہ ازجی، خیاط، مقرئ، ابو نصر، ابن قنیدہ؛ امام ذہبی نے انہیں صالح شیخ اور ثقہ کہا۔',[0]),
]),
('علم اور وفات',[
 ('انہوں نے ابو الوقت سے «صحیح بخاری»، «مسند عبد»، «دارمی» اور «جزء ابی الجہم» سنی؛ ابو زرعہ سے «مسند شافعی» سنی؛ قاضی عبد القاہر سے امام نسائی کی «مسند مالک» کا تیسرا جزء سنا؛ اور ابو الفتح ابن بطی سے ابن ابی الدنیا کی «القناعۃ» سنی، البتہ آخر کا کچھ حصہ رہ گیا۔ انہوں نے وزیر عون سے بھی سنا۔',[1,2,4]),
 ('ان سے ابن دبیثی، ابن نجار، سیف ابن المجد، ابو اسحاق ابن واسطی، ابو الفرج ابن زین، عماد ابن طبال اور دوسروں نے روایت کی، اور ان کا سماع درست تھا۔ وہ شوال 626 ہجری میں فوت ہوئے، اور ان کی عمر اسی سال سے کچھ اوپر تھی۔',[5,6]),
]),
])
build(2997,'ibn_wardan',5853,NS[2086]['ur'],NS[2086]['ar'],'',[
('تعارف اور وفات',[
 ('عبد الوہاب بن عتیق بن ہبۃ اللہ بن وردان عامری، مصری، مالکی، ابو المیمون؛ امام ذہبی نے انہیں مصریوں کے مفید اور امام کہا۔ انہوں نے سات قراءتوں کے ساتھ ایک جماعت پر پڑھا اور ابن بری نحوی اور دوسرے بہت سے لوگوں سے سنا۔ وہ 626 ہجری میں فوت ہوئے۔',[0,1,2,3]),
]),
])
