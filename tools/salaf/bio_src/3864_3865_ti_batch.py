#!/usr/bin/env python3
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from ti_build import build_ti
NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
assert len(NS)==2952
P=[
('ابو بکر قاسم بن عیسیٰ عصار دمشقی رحمہ اللہ','القاسم بن عيسى أبو بكر العصار الدمشقي'),
('محمد بن مسور بن عمر اندلسی رحمہ اللہ','محمد بن المسور بن عمر الأندلسي'),
]
NS=NS+[{'ur':a,'ar':b,'grp':2} for a,b in P]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
K=2952
def B(sid,fn,R,num,i,spec): build_ti(sid,fn,R,num,NS[K+i]['ur'],NS[K+i]['ar'],spec)
def one(i,fn,R,num,segs,txt): B(3864+i,fn,R,num,i,[('تعارف',[(txt,segs)])])
one(0,'qasim_isa',6182,546,[0,1,2,3],'وہ ابو بکر قاسم بن عیسیٰ عصار ہیں، دمشق کے مشہور رہنے والے اور ثقہ۔ انہوں نے مؤمل بن اہاب، ابراہیم بن یعقوب جوزجانی، عبد السلام بن عتیق، موسیٰ بن عامر مری اور ان کے ہم طبقہ لوگوں سے سنا۔ ان سے محمد بن حمید بن معتوق، ابو ہاشم عبد الجبار، محمد بن مظفر، ابو بکر ربعی، ابو احمد حاکم اور ابن مقری نے روایت کی۔')
one(1,'muhammad_miswar',6462,253,[0,1,2,3],'وہ محمد بن مسور بن عمر بن محمد اندلسی ہیں، بنو ہاشم کے آزاد کردہ۔ انہوں نے محمد بن وضاح اور محمد خشنی سے روایت کی۔ وہ ثقہ، فقہ کے حافظ، احکام میں مشورہ دینے والے اور زاہد تھے۔')
