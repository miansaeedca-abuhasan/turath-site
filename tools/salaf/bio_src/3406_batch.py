#!/usr/bin/env python3
"""Bio 3406 (Tarikh Baghdad): Abd al-Malik b. Abi Bashir."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from ti_build import build_bg
NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
assert len(NS)==2495
NS=NS+[
{'ur':'عبد الملک بن ابی بشیر مدائنی رحمہ اللہ','ar':'عبد الملك بن أبي بشير البصري','grp':1},
]
json.dump(NS,open('tools/salaf/new_sections.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
b=2495
build_bg(3406,'abdulmalik_abibashir',5225,NS[b]['ur'],NS[b]['ar'],[
('تعارف',[
 ('وہ عبد الملک بن ابی بشیر ہیں، اصلاً بصری، مدائن میں سکونت اختیار کی اور وہیں حدیث بیان کی؛ اسی لیے انہیں مدائنی بھی کہا جاتا ہے۔ انہوں نے عکرمہ مولیٰ ابن عباس اور عبد اللہ بن مساور سے سنا، اور ان سے لیث بن ابی سلیم اور سفیان ثوری نے روایت کی۔',[0,1,8,9,11]),
]),
('اہل علم کی گواہی',[
 ('سفیان ثوری نے فرمایا: وہ سچ بولنے والے بزرگ تھے۔ یحییٰ بن سعید قطان نے فرمایا: ثقہ تھے۔ امام احمد بن حنبل نے فرمایا: مدائن کے رہنے والے ہیں؛ سفیان نے کہا: صدق والے آدمی تھے؛ اور اثرم کے مطابق امام احمد نے فرمایا: لوگوں کے بقول وہ صالح بزرگ تھے۔ یحییٰ بن معین، یعقوب بن سفیان اور عجلی نے بھی انہیں ثقہ کہا۔',[5,10,12,13,14,6,15]),
]),
])
