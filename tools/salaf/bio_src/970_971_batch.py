#!/usr/bin/env python3
"""Writes bio 937..940 (Siyar rows 663 684 687; Siyar only)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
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




build(970,'abu_qurra_zabidi',1693,'ابو قرہ موسیٰ بن طارق زبیدی رحمہ اللہ','أبو قرة موسى بن طارق الزبيدي رحمه الله','',[
('تعارف',[
 ('ابو قرہ موسیٰ بن طارق زبیدی، زبید (یمن) کے قاضی؛ امام ذہبی نے انہیں محدث، امام اور حجت لکھا۔ انہوں نے سفر کیا اور موسیٰ بن عقبہ، ابن جریج اور کئی اور لوگوں سے لکھا۔ ان سے امام احمد بن حنبل اور ابو حمہ محمد بن یوسف زبیدی نے روایت کی۔ انہوں نے «سنن» بھی تالیف کی۔',[0,1,2,3]),
 ('ان سے صرف نسائی نے روایت لی۔ امام ذہبی نے کہا: میں انہیں ثقہ ہی جانتا ہوں۔',[4]),
 ('حمزہ سہمی نے امام دارقطنی سے پوچھا کہ ابو قرہ کبھی «اخبرنا» نہیں کہتے، «ذکر فلان» کہتے ہیں، اس میں کیا علت ہے؟ دارقطنی نے کہا: یہ سب ان کا سنا ہوا ہے؛ ان کی کتابوں کو آفت پہنچی تھی تو انہوں نے احتیاط (ورع) کی اور «ذکر فلان» کہنے لگے۔',[5])])])

build(971,'hammad_masada',1698,'حماد بن مسعدہ تمیمی بصری رحمہ اللہ','حماد بن مسعدة التميمي البصري رحمه الله','',[
('تعارف',[
 ('حماد بن مسعدہ ابو سعید تمیمی (کہا گیا: باہلی)، آزاد کردہ، بصری؛ امام ذہبی نے انہیں حافظ اور حجت لکھا۔ ان کی حدیث صحاح ستہ میں ہے۔',[0]),
 ('انہوں نے ہشام بن عروہ، یزید بن ابی عبید، ابن عون، سلیمان تیمی، ابن جریج اور عبیداللہ بن عمر جیسے لوگوں سے روایت کی۔ ان سے ابن راہویہ، احمد بن حنبل، یحییٰ بن ابی طالب اور احمد بن فرات وغیرہ نے روایت کی۔ ابو حاتم نے انہیں ثقہ کہا۔ وہ 202 ہجری کے رجب میں فوت ہوئے۔',[1,2,3,4])])])
