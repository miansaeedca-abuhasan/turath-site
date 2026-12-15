#!/usr/bin/env python3
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from ti_build import build_ti
NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
assert len(NS)==2886
P=[
('خلید بن عبد اللہ عصری بصری رحمہ اللہ','خليد بن عبد الله العصري البصري'),
('فضیل بن فضالہ ہوزنی شامی رحمہ اللہ','فضيل بن فضالة الهوزني الشامي'),
]
NS=NS+[{'ur':a,'ar':b,'grp':1} for a,b in P]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
K=2886
def B(sid,fn,R,num,i,spec): build_ti(sid,fn,R,num,NS[K+i]['ur'],NS[K+i]['ar'],spec)
B(3798,'khulayd_asri',1830,256,0,[('تعارف',[
 ('وہ خلید بن عبد اللہ عصری، بصری ہیں۔ انہوں نے سیدنا زید بن صوحان رضی اللہ عنہ سے قرآن پڑھا، اور سیدنا ابو درداء، سیدنا سلمان فارسی، سیدنا علی رضی اللہ عنہم اور احنف بن قیس سے روایت کی۔ ان سے قتادہ، ابان بن ابی عیاش اور ابو اشہب عطاردی نے روایت کی۔ امام ذہبی نے کہا: وہ ثقہ ہیں۔',[0,1,2]),
])])
B(3799,'fudayl_fadala',2024,209,1,[('تعارف',[
 ('وہ فضیل بن فضالہ ہوزنی، شامی ہیں۔ انہوں نے نبی صلی اللہ علیہ وسلم سے مرسل روایت کی، اور سیدنا عبد اللہ بن بسر اور سیدنا فضالہ بن عبید رضی اللہ عنہما سے روایت کی۔ ان سے محمد بن ولید زبیدی، صفوان بن عمرو اور معاویہ بن صالح نے روایت کی۔ امام ذہبی نے کہا: وہ ثقہ تھے۔',[0,1]),
])])
