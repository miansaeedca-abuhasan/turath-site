#!/usr/bin/env python3
"""Writes tools/salaf/bio/368_yazid_sumayya.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1143
S=segs(row(R));PG=locate(S,40)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 6/%s}}'%(a if a==b else '%d–%d'%(a,b))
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
N='ہم اس سند پر حکم نہیں لکھتے۔'
parts=[]
def part(h,*ps): parts.append({'h':h,'p':list(ps)})
part('تعارف',
 P('یزید بن ابی سمیہ، ابو صخر ایلی رحمہ اللہ۔ امام ذہبی نے انہیں محدث لکھا ہے۔ انہوں نے ابن عمر، ابو بکر بن عبدالرحمن اور عمر بن عبدالعزیز سے روایت کی۔ ان سے حسین بن رستم، عبدالجبار بن عمر، سعدان بن سالم ایلی، ہشام بن سعد اور دوسروں نے روایت کی۔',[0,1,2]),
 P('وہ عمر بن عبدالعزیز کے پاس وفد بن کر گئے، اور امام ذہبی نے انہیں سچے اور بہت رونے والے علماء میں سے لکھا ہے۔ ابو زرعہ نے انہیں ثقہ کہا۔',[3,4]))
part('عبادت',
 P('واقدی نے کہا: وہ عبادت گزاروں میں سے تھے، ساری رات نماز پڑھتے اور روتے تھے۔ ان کے ساتھ گھر میں ایک یہودی عورت رہتی تھی، وہ ان پر رحم کھا کر روتی۔ انہوں نے ایک بار دعا میں کہا: اے اللہ! یہ یہودی عورت میرے لیے رحم کھا کر روئی، حالانکہ اس کا دین میرے دین کے خلاف ہے، تو تو میری رحمت کا زیادہ حق دار ہے۔',[5,6]))
out=[{'replace':418,'ur':'یزید بن ابی سمیہ ایلی رحمہ اللہ','ar':'يزيد بن أبي سمية الأيلي رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/133)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/368_yazid_sumayya.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
