#!/usr/bin/env python3
"""Writes bio 3034."""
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
assert len(NS)==2123
NS=NS+[
{'ur':'ابو محمد عبد العزیز بن دلف، ابن دلف بغدادی، مقرئ رحمہ اللہ','ar':'ابن دلف عبد العزيز بن دلف البغدادي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3034,'ibn_dulaf',5944,NS[2123]['ur'],NS[2123]['ar'],'',[
('تعارف',[
 ('عبد العزیز بن دلف بن ابی طالب بغدادی، مقرئ، ناسخ، خازن، ابو محمد؛ امام ذہبی نے انہیں شیخ، امام، مقرئ اور مجود کہا۔ ان کی ولادت 550 ہجری کے کچھ بعد ہوئی۔',[0,1]),
]),
('علم، عبادت اور وفات',[
 ('انہوں نے روایات کے ساتھ قراءت ابن عساکر بطائحی، ابو الحارث احمد بن سعید عسکری، یعقوب حربی اور احمد بن محمد بن قاص وغیرہ پر پڑھی؛ ان پر شیخ عبد الصمد بن ابی الجیش نے قراءت پڑھی۔ حدیث ابو علی احمد بن محمد رحبی، خدیجہ نہروانیہ، شہدہ ابریہ اور دوسروں سے سنی؛ اور شہدہ پر «موطا مالک» قعنبی کی روایت سے، آجری کی «محاسبۃ النفس» اور «الغرباء»، اور «ابن بختری کی چھ مجلسیں» سنیں۔',[2,3,4,7]),
 ('ان سے رشید محمد ابن ابی القاسم اور دوسروں نے روایت کی؛ اجازت سے فاطمہ بنت سلیمان، قاضی، ابن سعد اور ایک جماعت نے۔ مستنصر نے انہیں اپنے کتب خانے کا نگران بنایا۔ امام ذہبی نے کہا: وہ عادل، ثقہ، امام، صالح، نیک، عبادت گزار، بڑی شان اور عجیب جلالت والے تھے اور ان میں لوگوں کے لیے نفع تھا۔ ابن نجار نے ان سے روایت کی اور کہا: وہ ہمیشہ نماز اور روزے میں رہتے، بہت عبادت کرتے اور لوگوں کی مصلحتوں میں دوڑ دھوپ کرنے والے تھے؛ آنکھوں نے ان جیسا نہیں دیکھا۔ وہ صفر 637 ہجری میں فوت ہوئے۔',[5,6,8,9,10]),
]),
])
