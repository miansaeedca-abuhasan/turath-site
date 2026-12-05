#!/usr/bin/env python3
"""Writes tools/salaf/bio/424_imran_muslim.json (Siyar row 1209)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1209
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
 P('عمران بن مسلم بصری، «قصیر» کے نام سے مشہور، ابو بکر، اللہ والے، عبادت گزار اور صوفی رحمہ اللہ۔ کسی نے ان کے والد کا نام میسرہ بھی بتایا ہے۔ انہوں نے ابو رجاء عطاردی، ابراہیم تیمی، عطاء، ابن سیرین، حسن اور نافع سے روایت کی، اور ایک قول ہے کہ انس رضی اللہ عنہ سے بھی روایت کی۔ ان کا شمار چھوٹے تابعین میں ہوتا ہے۔',[0,1,2,3,8]),
 P('ان سے بشر بن مفضل، یحییٰ قطان، عثمان بن زائدہ اور کئی لوگوں نے روایت کی، ان کے آخری شاگرد عبداللہ بن رجاء غدانی ہیں۔ البتہ یحییٰ قطان کے بقول وہ تقدیر کے بارے میں (قدری) رائے رکھتے تھے۔',[4]))
part('ائمہ کے اقوال',
 P('احمد بن حنبل اور دیگر نے انہیں ثقہ کہا۔ ابن عدی نے انہیں اپنی «الکامل» میں ذکر کیا اور ان کی کچھ احادیث کو منکر ٹھہرایا، اور امام ذہبی نے کہا کہ میرے نزدیک وہ قوی ہیں۔',[5,6]),
 P('ان سے نقل کیا جاتا ہے کہ انہوں نے اللہ تعالیٰ سے عہد کیا تھا کہ غلبۂ نیند کے سوا نہیں سوئیں گے۔ اس نقل پر ہم حکم نہیں لکھتے۔',[7]))
out=[{'replace':474,'ur':'عمران بن مسلم قصیر رحمہ اللہ','ar':'عمران بن مسلم القصير رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/225)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/424_imran_muslim.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
