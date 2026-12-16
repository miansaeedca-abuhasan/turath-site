#!/usr/bin/env python3
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from ti_build import build_bg
NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
assert len(NS)==4068
P=[('ابو الصہباء ولاد بن علی بن سہل تیمی کوفی رحمہ اللہ','ولاد بن علي بن سهل أبو الصهباء التيمي الكوفي')]
NS=NS+[{'ur':a,'ar':b,'grp':2} for a,b in P]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
b=4068
def one(i,fn,R,spec): build_bg(4979+i,fn,R+1,NS[b+i]['ur'],NS[b+i]['ar'],spec,key='sh23764',book='تاریخ بغداد، خطیب بغدادی')
one(0,'walad_ali_sahl',7250,[('تعارف',[('وہ ابو الصہباء ولاد بن علی بن سہل تیمی کوفی ہیں۔ وہ بغداد آئے اور وہاں ابو جعفر بن دحیم شیبانی سے حدیث روایت کی۔',[0])]),('اہل علم کا بیان',[('خطیب بغدادی کہتے ہیں: ہم نے ان سے لکھا اور وہ ثقہ تھے۔',[1])]),('ولادت و وفات',[('ان کی ولادت جمادی الاولیٰ 343 ہجری میں ہوئی، اور وہ بدھ کے دن، 11 صفر 413 ہجری کو بغداد میں فوت ہوئے اور اس کے بعد مقبرہ کناس میں دفن ہوئے۔',[5])])])
