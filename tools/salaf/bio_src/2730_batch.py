#!/usr/bin/env python3
"""Writes bio 1494..; Siyar only)."""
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
assert len(NS)==1819
NS=NS+[
{'ur':'ابو الحجاج یوسف بن دوناس، فندلاوی مغربی مالکی رحمہ اللہ','ar':'الفندلاوي أبو الحجاج يوسف بن دوناس المغربي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(2730,'fandalawi',5159,NS[1819]['ur'],NS[1819]['ar'],'',[
('تعارف',[
 ('ابو الحجاج یوسف بن دوناس مغربی، فندلاوی، مالکی؛ امام ذہبی نے انہیں امام کہا۔ وہ بانیاس کے خطیب اور پھر دمشق میں مالکیہ کے مدرس رہے۔ انہوں نے «الموطأ» عالی سند کے بجائے نازل سند سے روایت کی۔',[0,1]),
]),
('اہل علم کے اقوال',[
 ('امام ابن عساکر نے ان سے روایت کی اور کہا: وہ خوش مزاج اور میٹھی گفتگو والے تھے، اہل سنت کے مذہب کے لیے نہایت سخت جذبہ رکھنے والے، سخی، تکلف سے دور اور مضبوط دل والے تھے۔',[2]),
]),
('ایک واقعہ',[
 ('ابو تراب بن قیس بیان کرتے ہیں کہ ایک شخص حشویہ کا سا عقیدہ رکھتا تھا اور ان کے رد کی وجہ سے فندلاوی سے بغض رکھتا تھا۔ وہ حج کو نکلا تو قید ہو گیا اور اسے کنویں میں ڈال کر اوپر پتھر رکھ دیا گیا۔ ایک رات اس نے آواز سنی: اپنا ہاتھ دو۔ اس نے ہاتھ دیا تو وہ باہر نکل آیا، دیکھا تو وہ فندلاوی تھے، جنہوں نے کہا: جس عقیدے پر تم تھے اس سے توبہ کرو، تو اس نے توبہ کر لی۔ (اس بیان کی سند کے بارے میں سیر میں کوئی حکم مذکور نہیں۔)',[2,3,4,5]),
]),
('شہادت',[
 ('فندلاوی اور دمشق کے زاہد عبد الرحمٰن حلحولی ہفتے کے دن ربیع الاول 543 ہجری میں نیرب کے مقام پر، صلیبیوں کی جنگ اور دمشق کے محاصرے کے دوران شہید ہوئے۔ فندلاوی کو باب الصغیر کے باہر دفن کیا گیا اور حلحولی کو پہاڑ میں۔ اللہ ان دونوں پر رحم فرمائے۔',[8]),
]),
])
