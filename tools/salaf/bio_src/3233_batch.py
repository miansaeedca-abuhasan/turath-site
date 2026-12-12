#!/usr/bin/env python3
"""Writes bio 3233."""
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
assert len(NS)==2322
NS=NS+[
{'ur':'ابو الفضل جعفر بن زید بن جامع بن حسین طائی شامی حموی رحمہ اللہ','ar':'جعفر بن زيد بن جامع بن حسين الطائي','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3233,'jafar_zayd_tai',5259,NS[2322]['ur'],NS[2322]['ar'],'',[
('تعارف',[
 ('جعفر بن زید بن جامع بن حسین طائی شامی حموی، کنیت ابو الفضل اور لقب ابو زید؛ امام ذہبی نے انہیں امام اور فاضل کہا۔ وہ بغداد میں قطفتا کے محلے میں رہتے تھے۔',[0,1]),
 ('ابن نجار نے کہا: انہوں نے ابو الحسین مبارک اور ابو سعد احمد (عبد الجبار صیرفی کے دونوں بیٹوں)، ابو بکر محمد بن احمد بن حسین، ابو طالب یوسفی، ابو القاسم بن حصین اور ابو العز بن کادش سے بہت سنا؛ وہ اپنے ہاتھ سے بہت لکھتے تھے، ان کی تحریر ضبط والی تھی، انہوں نے کچھ تخریجیں بھی کیں، اور وہ دین داری، نیکی اور اچھے طریقے کے ساتھ مشہور تھے۔',[2]),
 ('ان سے ابو الفرج ابن جوزی اور ابو عبد اللہ ابن زبیدی نے روایت کی۔ سمعانی نے کہا: وہ نیک، خیر والے، بہت عبادت کرنے والے، ہمیشہ تلاوت کرنے والے اور اپنے آپ میں مشغول رہنے والے بزرگ تھے؛ وہ ایک جمعہ سے دوسرے جمعہ تک ہی گھر سے نکلتے تھے؛ میں نے ان سے لکھا۔',[3,4]),
 ('انہوں نے خود کہا: میں 483 یا 485 ہجری میں پیدا ہوا۔ وہ ذو الحجہ 554 ہجری میں فوت ہوئے۔ امام ذہبی نے کہا: ان کی ایک کتاب «البرہان» سنت کے بارے میں ہے جو ہم نے سنی؛ اس میں کچھ اعتراضات ہیں۔',[6,7,8]),
 ('ان کی سند سے امام شافعی رحمہ اللہ کا یہ قول مروی ہے: ہم قرآن اور سنت میں آنے والی ان صفات کو ثابت مانتے ہیں اور اللہ تعالیٰ سے مشابہت کی نفی کرتے ہیں جیسے اس نے اپنی ذات سے نفی کی ہے، چنانچہ فرمایا: ﴿لَيْسَ كَمِثْلِهِ شَيْءٌ﴾ [الشورىٰ: ۱۱]۔',[9]),
]),
])
