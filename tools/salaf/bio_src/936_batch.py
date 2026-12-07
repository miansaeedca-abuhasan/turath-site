#!/usr/bin/env python3
"""Writes bio 936 (Siyar row 646; Siyar only)."""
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



build(936,'abdurrahman_abd_qari',646,'عبدالرحمن بن عبد قاری مدنی رحمہ اللہ','عبد الرحمن بن عبد القاري المدني رحمه الله','',[
('تعارف',[
 ('عبدالرحمن بن عبد قاری مدنی رحمہ اللہ، ان کی صحبت کے بارے میں کہا جاتا ہے کہ انہیں شرف صحبت حاصل ہے؛ وہ نبوت کے زمانے میں پیدا ہوئے۔ ان کی روایت کتب ستہ میں ہے۔',[0]),
 ('امام ابو داؤد نے کہا: انہیں بچپن میں نبی صلی اللہ علیہ وسلم کے پاس لایا گیا۔',[1]),
 ('زبیر بن بکار نے کہا: عضل اور قارہ، یثیع بن ہون بن خزیمہ بن مدرکہ کے بیٹے ہیں۔',[2])]),
('اساتذہ اور شاگرد',[
 ('امام ذہبی نے لکھا: انہوں نے عمر، ابو طلحہ، ابو ایوب رضی اللہ عنہم وغیرہ سے روایت کی۔ ان سے سائب بن یزید (اپنے مقدم ہونے کے باوجود)، عروہ، اعرج، زہری، ایک جماعت اور ان کے بیٹے محمد نے روایت کی۔',[3,4]),
 ('ابن معین نے انہیں ثقہ قرار دیا۔',[5])]),
('وفات',[
 ('ابن سعد نے کہا: وہ 80 ہجری میں مدینہ میں فوت ہوئے اور اس وقت ان کی عمر 78 سال تھی۔',[6])])])
