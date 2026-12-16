#!/usr/bin/env python3
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from ti_build import build_bg
NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
assert len(NS)==3522
P=[('ابو العباس احمد بن محمد بن احمد بن محمد کبشی رحمہ اللہ','أحمد بن محمد بن أحمد بن محمد بن الصباح أبو العباس الكبشي')]
NS=NS+[{'ur':a,'ar':b,'grp':2} for a,b in P]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
build_bg(4435,'kabshi',2537,NS[3522]['ur'],NS[3522]['ar'],[('تعارف',[('وہ ابو العباس احمد بن محمد بن احمد بن محمد بن صباح بن یزید بن شیرزاذ کبشی ہیں، جو کبش نامی مقام کی طرف منسوب تھے اور اصل میں ہرات کے رہنے والے تھے۔ انہوں نے ابو العباس برثی قاضی، ابراہیم بن اسحاق حربی، معاذ بن مثنیٰ عنبری اور احمد بن قاسم بن مساور جوہری وغیرہ سے حدیث سنی۔ ان سے ہلال بن محمد حفار اور ابو بکر احمد بن محمد المعروف ابو درہ سقاء حربی نے روایت کی، اور وہ ثقہ تھے۔',[0,1])]),('وفات',[('خطیب بغدادی کہتے ہیں: مجھے خبر پہنچی کہ یہ شیخ 354 ہجری میں فوت ہوئے۔',[4])])],key='sh23764',book='تاریخ بغداد، خطیب بغدادی')
