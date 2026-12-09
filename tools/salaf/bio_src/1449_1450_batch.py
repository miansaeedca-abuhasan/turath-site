#!/usr/bin/env python3
"""Writes bio 1449..1450; Siyar only)."""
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






build(1449,'muhammad_jafar_ayan',2761,'امام ابو بکر محمد بن جعفر بن اعین بغدادی رحمہ اللہ','الإمام أبو بكر محمد بن جعفر بن أعين البغدادي رحمه الله','',[
('تعارف',[
 ('ابو بکر محمد بن جعفر بن اعین بغدادی؛ امام ذہبی کے الفاظ میں محدث اور صادق تھے۔ انہوں نے مصر میں عفان بن مسلم، عاصم بن علی اور ابو بکر بن ابی شیبہ سے روایت کی؛ ان سے طبرانی، محمد بن عبد اللہ بن حیویہ اور ایک جماعت نے روایت کی۔ خطیب بغدادی نے انہیں ثقہ قرار دیا۔ وہ 293 ہجری میں فوت ہوئے۔ رحمہ اللہ۔',[0,1,2,3,4])])])

build(1450,'ibn_imam_rabai',2764,'امام ابو بکر محمد بن جعفر بن محمد ربعی (ابن الامام) رحمہ اللہ','الإمام أبو بكر محمد بن جعفر بن محمد الربعي ابن الإمام رحمه الله','',[
('تعارف',[
 ('ابو بکر محمد بن جعفر بن محمد ربعی، حنفی، بغدادی، ابن الامام، دمیاط میں مقیم؛ امام ذہبی کے الفاظ میں شیخ، محدث اور ثقہ تھے۔ انہوں نے احمد بن یونس یربوعی، اسماعیل بن ابی اویس، علی بن مدینی اور ان کے طبقے سے سنا؛ ان سے امام نسائی نے اپنی ’’سنن‘‘ میں روایت کی اور کہا: وہ ثقہ ہیں؛ اور ابو علی بن ہارون، ابن عدی، ابو بکر محمد بن علی نقاش، سلیمان طبرانی اور دوسروں نے بھی روایت کی۔ وہ عید الاضحیٰ کے دن 303 ہجری میں فوت ہوئے۔ رحمہ اللہ۔',[0,1,2,3])])])
