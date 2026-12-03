#!/usr/bin/env python3
"""Writes tools/salaf/bio/124_zayd_hasan.json (Siyar row 825)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=825
S=segs(row(R));PG=locate(S,25)
def fn(sg): return '{{سیر اعلام النبلاء، امام ذہبی، 4/487}}'
def P(t,sg): return t.rstrip()+fn(sg)
def FS(v,pg): return '{{الطبقات الکبریٰ، امام ابن سعد، %d/%s}}'%(v,pg)
def PS(t,v,pg): return t.rstrip()+FS(v,pg)
def FH(v,pg): return '{{حلیۃ الاولیاء، ابو نعیم اصبہانی، %d/%s}}'%(v,pg)
def PH(t,v,pg): return t.rstrip()+FH(v,pg)
def FI(v,pg): return '{{الاصابہ فی تمییز الصحابہ، حافظ ابن حجر، %d/%s}}'%(v,pg)
def PI(t,v,pg): return t.rstrip()+FI(v,pg)
def FT(v,pg): return '{{تاریخ الاسلام، امام ذہبی، %d/%s}}'%(v,pg)
def PT(t,v,pg): return t.rstrip()+FT(v,pg)
def FD(v,pg): return '{{تاریخ دمشق، امام ابن عساکر، %d/%s}}'%(v,pg)
def PD(t,v,pg): return t.rstrip()+FD(v,pg)
def FI(v,pg): return '{{الاصابہ فی تمییز الصحابہ، حافظ ابن حجر، %d/%s}}'%(v,pg)
def PI(t,v,pg): return t.rstrip()+FI(v,pg)
def FT(v,pg): return '{{تاریخ الاسلام، امام ذہبی، %d/%s}}'%(v,pg)
def PT(t,v,pg): return t.rstrip()+FT(v,pg)
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
vol=4
part('شخصیت کا خلاصہ',
 P('شہرت: زید بن حسن بن علی بن ابی طالب رحمہ اللہ، حسن بن حسن کے بھائی۔',[0]),
 P('نسبت: رسول اللہ صلی اللہ علیہ وسلم کے نواسے سیدنا حسن رضی اللہ عنہ کے بیٹے؛ مدینہ کے امیر حسن بن زید کے والد۔',[0]),
 P('وفات: سو ہجری کے بعد؛ سال کی تعیین مذکور نہیں۔',[6]))
part('اساتذہ',
 P('انہوں نے اپنے والد اور سیدنا ابن عباس رضی اللہ عنہما سے روایت کی۔',[1]),
 P('ان سے روایت کرنے والوں میں ان کے بیٹے، یزید بن عیاض بن جعدبہ، ابو معشر نجیح اور عبد الرحمن بن ابی الموال شامل ہیں۔',[2]))
part('ثقاہت',
 P('ابن حبان نے انہیں «الثقات» میں ذکر کیا ہے۔',[3]))
part('مقام و مرتبہ',
 P('عمر بن عبد العزیز نے لکھا: زید بن حسن بنو ہاشم کے شریف ہیں، لہٰذا رسول اللہ صلی اللہ علیہ وسلم کے صدقات انہیں ادا کرو۔',[4]))
part('اوصاف',
 P('کہا گیا ہے کہ لوگ ان کے جسم کی عظمت پر تعجب کرتے تھے۔ وہ سخی تھے، ان کی تعریف کی جاتی تھی اور ان کا مرتبہ بڑا تھا۔ ان کی عمر ستر سال ہوئی اور شاعروں نے ان کی مدح میں اشعار کہے۔ یہ بات «وقیل» (کہا گیا ہے) کے ساتھ ہے، ہم اس پر حکم نہیں لکھتے۔',[5]))
part('وفات',
 P('ان کی وفات سو ہجری کے بعد ہوئی؛ سال کی تعیین مذکور نہیں۔',[6]))
out=[{'replace':174,'ur':'زید بن حسن بن علی رحمہ اللہ','ar':'زيد بن الحسن بن علي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (4/487)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/124_zayd_hasan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts))
