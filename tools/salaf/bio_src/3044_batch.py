#!/usr/bin/env python3
"""Writes bio 3044."""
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
assert len(NS)==2133
NS=NS+[{'ur':'ابو الطاہر اسماعیل بن ظفر، ابن ظفر منذری مقدسی، محدث رحمہ اللہ','ar':'ابن ظفر إسماعيل بن ظفر المنذري المقدسي','grp':2}]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build(3044,'ibn_zafar',5973,NS[2133]['ur'],NS[2133]['ar'],'',[
('تعارف',[
 ('اسماعیل بن ظفر بن احمد بن ابراہیم بن مفرج بن منصور بن ثعلب بن عنیبہ منذری، مقدسی، نابلسی، پھر دمشقی، حنبلی، ابو الطاہر؛ امام ذہبی نے انہیں شیخ، امام، محدث، بہت سفر کرنے والے، صالح اور عبادت گزار کہا۔ ان کی ولادت دمشق میں 574 ہجری میں ہوئی۔',[0,1]),
]),
('طلب علم اور شیوخ',[
 ('انہوں نے ابو المکارم لبان، محمد بن ابی زید کرانی اور اصبہان میں ابو جعفر صیدلانی سے سنا؛ ابو القاسم بوصیری اور مصر میں اسماعیل بن یاسین سے؛ بغداد میں مبارک ابن معطوش، ابو الفرج ابن جوزی اور ابن ابی المجد حربی سے؛ نیشاپور میں ابو سعد صفار، منصور فراوی اور کئی دوسروں سے؛ حران میں حافظ عبد القادر سے سنا اور ایک مدت ان کے ساتھ رہے؛ اور مکہ میں ابن حصری سے سنا اور ان کی خاطر ایک سال وہاں مجاور رہے۔ وہ عالم تھے، فقر کے باوجود پاک دامن رہے اور بہت سفر کرنے والے تھے۔',[2]),
 ('امام ذہبی نے کہا: انہوں نے بہت کچھ نقل کیا، البتہ ان کا خط مشہور مگر گھٹیا تھا۔',[6]),
]),
('شاگرد، توصیف اور وفات',[
 ('ان سے برزالی، منذری، ابن حلوانیہ، عماد ابراہیم ماسح، عماد اسماعیل ابن طبال، حسام عبد الحمید یونینی، بدر حسن ابن خلال، شمس محمد ابن واسطی، نجم موسیٰ شقراوی، فخر اسماعیل ابن عساکر، قاضی حنبلی اور کئی دوسروں نے روایت کی۔',[3]),
 ('ابن حاجب نے کہا: وہ نیک بندے، مروّت والے تھے، باوجود شدید فقر کے۔ وہ شوال 639 ہجری میں قاسیون میں فوت ہوئے۔',[4,5]),
]),
])
