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





build(980,'ismail_maslama',1873,'اسماعیل بن مسلمہ قعنبی ابو بشر رحمہ اللہ','إسماعيل بن مسلمة القعنبي أبو بشر رحمه الله','',[
('تعارف',[
 ('اسماعیل بن مسلمہ، ابو بشر قعنبی، امام عبداللہ بن مسلمہ قعنبی کے بھائی تھے۔ انہوں نے شعبہ، وہیب اور دونوں حماد سے روایت کی؛ ان سے ابو زرعہ، ابو حاتم، ابو یزید قراطیسی، یحییٰ بن عثمان بن صالح اور بہت سوں نے روایت کی۔ ابو حاتم نے کہا: صدوق ہیں۔',[0,1,2,3]),
 ('ان دونوں بھائیوں کے اور بھائی بھی تھے: یحییٰ، عبدالملک اور عبدالعزیز، مگر وہ مشہور نہیں۔',[4])]),
('وفات',[
 ('امام ذہبی نے لکھا کہ ابو بشر اسماعیل بن مسلمہ اپنے بھائی قعنبی سے پہلے 217 ہجری میں مصر میں فوت ہوئے۔',[0])])])
