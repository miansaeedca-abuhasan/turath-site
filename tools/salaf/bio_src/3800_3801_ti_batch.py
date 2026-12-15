#!/usr/bin/env python3
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from ti_build import build_ti
NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
assert len(NS)==2888
P=[
('ابو روح حرمی بن عمارہ عتکی بصری رحمہ اللہ','حرمي بن عمارة بن أبي حفصة أبو روح العتكي'),
('جنید حجام رحمہ اللہ','جنيد الحجام'),
]
NS=NS+[{'ur':a,'ar':b,'grp':2} for a,b in P]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
K=2888
def B(sid,fn,R,num,i,spec): build_ti(sid,fn,R,num,NS[K+i]['ur'],NS[K+i]['ar'],spec)
B(3800,'harami_umara',3788,81,0,[('تعارف',[
 ('وہ ابو روح حرمی بن عمارہ بن ابی حفصہ عتکی، بصری ہیں۔ انہوں نے قرہ بن خالد، ابو خلدہ خالد بن دینار، شعبہ اور ہشام بن حسان سے روایت کی، اور ہشام ان کے آخری شیخ تھے۔ ان سے علی بن مدینی، ابو حفص فلاس، بندار، ہارون حمال اور رمادی وغیرہ نے روایت کی۔ ابن معین نے کہا: صدوق۔ امام ذہبی نے کہا: ان کی وفات 201 ھ میں ہوئی۔',[0,2,3,4,5,6,7]),
])])
B(3801,'junayd_hajjam',3786,69,1,[('تعارف',[
 ('وہ جنید حجام ہیں۔ انہوں نے اپنے استاد ابو اسامہ زید حجام اور عکرمہ وغیرہ سے روایت کی۔ ان سے قتیبہ بن سعید، ابوبکر بن ابی شیبہ، علی بن محمد طنافسی، ہارون بن اسحاق اور حسن بن علی بن عفان عامری نے روایت کی۔ ابو زرعہ نے کہا: ثقہ۔',[0,1,2,3,4]),
])])
