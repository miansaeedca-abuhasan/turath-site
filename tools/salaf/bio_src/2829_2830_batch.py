#!/usr/bin/env python3
"""Writes bio 2829-2830."""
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
assert len(NS)==1918
NS=NS+[
{'ur':'ابو الفتوح احمد بن ابی الوفاء، ابن صائغ حنبلی بغدادی رحمہ اللہ','ar':'ابن الصائغ أبو الفتوح أحمد بن أبي الوفاء البغدادي','grp':2},
{'ur':'ابو المحاسن عمر بن علی، قرشی دمشقی رحمہ اللہ','ar':'القرشي أبو المحاسن عمر بن علي بن الخضر','grp':2},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(2829,'ibn_saigh',5448,NS[1918]['ur'],NS[1918]['ar'],'',[
('تعارف',[
 ('ابو الفتوح احمد بن ابی الوفاء بن عبد الرحمٰن بن عبد الصمد بغدادی، حنبلی، ابن صائغ؛ امام ذہبی نے انہیں امام اور مفتی کہا۔ وہ «غلام ابی الخطاب» کے نام سے معروف ہوئے کیونکہ انہوں نے ابو الخطاب کی خدمت کی اور ان سے پڑھا۔ ان کی ولادت 490 ہجری میں ہوئی۔',[0,1,2]),
]),
('تدریس اور شاگرد',[
 ('انہوں نے حران اور حلب میں ابو القاسم بن بنان سے «جزء ابن عرفہ» کی حدیث بیان کی۔ ابن نجار کہتے ہیں: انہوں نے حران میں درس دیا اور فتویٰ دیا۔ ان سے یوسف بن احمد شیرازی، حافظ عبد الغنی، ابو القاسم بن صصری، ابراہیم بن ابی الحسن زیات، ان کے دونوں بھائی برکات اور محمد، علی بن سلامہ خیاط، عمار بن عبد المنعم، فقیہ سلیمان بن احمد مقدسی اور ان کے بیٹے عبد الرزاق بن احمد نے روایت کی۔',[3,4,5]),
]),
('وفات',[
 ('ابن نجار کے مطابق ان کی وفات 576 ہجری میں ہوئی؛ امام ذہبی نے کہا: اور کہا گیا ہے کہ 575 ہجری میں۔',[5,6]),
]),
])
build(2830,'qurashi_muhasin',5450,NS[1919]['ur'],NS[1919]['ar'],'',[
('تعارف',[
 ('ابو المحاسن عمر بن علی بن خضر قرشی، زبیری، دمشقی، قاضی، حافظ؛ وہ کریمہ کے چچا تھے۔',[0]),
]),
('علم اور خدمات',[
 ('ابن دبیثی کہتے ہیں: وہ فقیہ، حافظ، عالم تھے، حدیث سے انہیں خاص لگاؤ تھا؛ انہوں نے دمشق، حلب، حران، موصل، کوفہ، بغداد اور حرمین میں سنا اور انہیں فہم عطا ہوا۔ انہوں نے ابو الدر رومی، ابن بن، ابو الوقت، ابو محمد ابن مادح اور بے شمار لوگوں سے سنا۔ انہیں شام کی طرف قاصد بنا کر بھیجا گیا اور انہوں نے «قضاء الحریم» کا منصب سنبھالا۔',[1,2,3]),
]),
('شاگرد اور وفات',[
 ('ان سے ان کے بیٹے عبد اللہ اور ابن حصری نے روایت کی۔ ان کی وفات ذی الحجہ 575 ہجری میں پچاس برس کی عمر میں ہوئی۔',[4,5]),
]),
])
