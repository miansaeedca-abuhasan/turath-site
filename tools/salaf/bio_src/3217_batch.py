#!/usr/bin/env python3
"""Writes bios 3217."""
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
assert len(NS)==2306
NS=NS+[
{'ur':'ابو علی حسن بن ابراہیم بن برہون فارقی، شافعی قاضی رحمہ اللہ','ar':'الفارقي أبو علي الحسن بن إبراهيم بن برهون','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3217,'hasan_fariqi',5007,NS[2306]['ur'],NS[2306]['ar'],'',[
('تعارف',[
 ('حسن بن ابراہیم بن برہون فارقی، کنیت ابو علی؛ امام ذہبی نے انہیں شیخ، امام، فقیہ اور شافعیہ کے شیخ کہا۔ ان کی ولادت میافارقین میں 433 ہجری میں ہوئی؛ وہاں انہوں نے ابو عبد اللہ محمد بن بیان کازرونی سے فقہ پڑھی، پھر بغداد گئے اور شیخ ابو اسحاق شیرازی کے ساتھ رہے یہاں تک کہ مہارت پائی اور «المہذب» حفظ کی، پھر ابو نصر بن صباغ سے فقہ پڑھی اور ان سے پوری «الشامل» حفظ کی۔',[0,1]),
 ('انہوں نے ابو جعفر بن مسلمہ، ابو الغنائم بن مامون اور ایک جماعت سے سنا؛ ان سے صائن بن عساکر اور ابو سعد بن عصرون وغیرہ نے روایت کی، اور ان پر شام کے فقیہ ابو سعد بن ابی عصرون نے فقہ پڑھی۔',[2,3,8]),
]),
('علم، ورع اور قضا',[
 ('سمعانی نے کہا کہ وہ امام، زاہد، پرہیزگار اور حق پر قائم تھے۔ ایک شاگرد بیان کرتے ہیں کہ ابو علی فارقی ہم سے کہتے: میں نے گزشتہ رات «المہذب» کا فلاں چوتھائی حصہ دہرایا اور «الشامل» کا فلاں چوتھائی دہرایا۔',[4]),
 ('انہوں نے واسط کی قضا سنبھالی تو ان کی تعریف ہوئی؛ ابن نجار کے مطابق وہ 485 ہجری میں واسط کے قاضی بنے اور 513 ہجری میں معزول ہوئے، پھر واسط ہی میں تدریس میں لگے رہے۔ ابن نجار نے کہا: وہ امام، پرہیزگار اور باوقار تھے، اللہ کے معاملے میں کسی ملامت کرنے والے کی ملامت کی پروا نہ کرتے، اور ذہین لوگوں میں شمار ہوتے تھے۔',[5,6,7]),
 ('وہ وفات تک اپنے حواس کے ساتھ فائدہ اٹھاتے رہے، پچانوے برس جیے اور محرم 528 ہجری میں فوت ہوئے۔',[5,8]),
]),
])
