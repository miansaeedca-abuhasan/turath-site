#!/usr/bin/env python3
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from ti_build import build_ti
NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
assert len(NS)==2957
P=[('معاذ بن رفاعہ زرقی مدنی رحمہ اللہ','معاذ بن رفاعة بن رافع الزرقي المدني')]
NS=NS+[{'ur':a,'ar':b,'grp':1} for a,b in P]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
K=2957
def B(sid,fn,R,num,i,spec): build_ti(sid,fn,R,num,NS[K+i]['ur'],NS[K+i]['ar'],spec)
B(3869,'muadh_rifaa',2047,243,0,[('تعارف',[('وہ معاذ بن رفاعہ بن رافع زرقی مدنی ہیں، عبید بن رفاعہ کے بھائی۔ انہوں نے اپنے والد اور سیدنا جابر بن عبد اللہ رضی اللہ عنہ سے روایت کی۔ ان سے ان کے بھتیجے کے بیٹے رفاعہ بن یحییٰ، یزید بن عبد اللہ بن ہاد، محمد بن اسحاق اور دوسروں نے روایت کی۔ وہ ثقہ ہیں۔',[0,1,2,3])])])
