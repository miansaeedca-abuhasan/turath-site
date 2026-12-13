#!/usr/bin/env python3
"""Writes bios 3235-3236."""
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
assert len(NS)==2324
NS=NS+[
{'ur':'ابو المعمر عبد اللہ بن سعد بن حسین بغدادی، خزیفہ رحمہ اللہ','ar':'خزيفة عبد الله بن سعد بن الحسين البغدادي','grp':2},
{'ur':'ابو محمد عبد اللہ بن علی بن عبد اللہ اصبہانی، طامذی رحمہ اللہ','ar':'الطامذي أبو محمد عبد الله بن علي بن عبد الله','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3235,'khuzayfa',5312,NS[2324]['ur'],NS[2324]['ar'],'',[
('تعارف',[
 ('عبد اللہ بن سعد بن حسین بغدادی ازجی، عطار، وزان، کنیت ابو المعمر، «خزیفہ» کے نام سے معروف؛ امام ذہبی نے انہیں امام، مقرئ اور مجود کہا۔ انہوں نے مختلف روایات کے ساتھ قرآن پڑھا اور ابو الخطاب سے فقہ پڑھی۔',[0,1]),
 ('انہوں نے نصر بن بطر، نعالی، ابو الفضل بن خیرون اور حسین بن بسری سے بہت سنا۔ وہ نیک، سچے، حدیث بیان کرنے پر صابر اور اچھے اخلاق والے تھے۔',[2,3]),
 ('ابن نجار نے کہا: ان سے ابن اخضر، احمد بن بندنیجی، عمر بن سہروردی اور طاؤس بن احمد دقاق نے روایت کی۔ وہ 480 ہجری میں پیدا ہوئے اور رجب 560 ہجری میں بغداد میں فوت ہوئے۔',[4]),
]),
])
build(3236,'tamidhi',5328,NS[2325]['ur'],NS[2325]['ar'],'',[
('تعارف',[
 ('عبد اللہ بن علی بن عبد اللہ بن عبد الرحمٰن اصبہانی طامذی، کنیت ابو محمد؛ امام ذہبی نے انہیں شیخ، امام، مقرئ، زاہد، معمر اور سلف کی باقی ماندہ نشانی کہا۔ طامذ اصبہان میں ایک جگہ ہے۔',[0,1]),
 ('انہوں نے ابو نصر عبد الرحمٰن بن محمد سمسار اور دوسروں سے سنا؛ پھر سفر کیا اور بصرہ میں جعفر بن محمد بن فضل عبادانی سے اور بغداد میں طراد بن محمد زینبی، ابن طلحہ نعالی اور ایک جماعت سے سنا۔ انہوں نے مشایخ پر حدیث پڑھی، لمبی عمر پائی اور لوگوں نے ان کی تین جزئیں تیار کیں۔',[2,3,4]),
 ('ان سے محمد بن مکی حنبلی، عبد القادر بن عبد اللہ رہاوی، محمد بن ابی غالب شعرانہ، محمد بن محمود رویدشتی اور ایک جماعت نے روایت کی؛ اور اجازت کے ساتھ کریمہ زبیریہ نے۔ وہ 20 شعبان 563 ہجری کو بڑی عمر میں فوت ہوئے۔',[5,6,7]),
]),
])
