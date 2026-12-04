#!/usr/bin/env python3
"""Writes tools/salaf/bio/246_abdulaziz_rufay.json (Siyar row 981)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=981
S=segs(row(R));PG=locate(S,60)
def fn(sg):
    ps=[PG[i][1] for i in sg if i<len(PG)]
    a,b=min(ps),max(ps)
    return '{{سیر اعلام النبلاء، امام ذہبی، 5/%s}}'%(a if a==b else '%d–%d'%(a,b))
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




























part('شخصیت کا خلاصہ',
 P('عبد العزیز بن رفیع، کنیت ابو عبداللہ، اسدی، طائفی، پھر کوفی تھے۔ امام ذہبی نے انہیں محدث اور ثقہ لکھا ہے۔ ان کی احادیث تقریباً ساٹھ ہیں۔ امام بخاری نے کہا: انہوں نے عائشہ رضی اللہ عنہا کو دیکھا۔',[0,4,8])),
part('اساتذہ اور شاگرد',
 P('انہوں نے ابن عباس، ابن عمر، انس بن مالک رضی اللہ عنہم، قاضی شریح، زید بن وہب، عبید بن عمیر اور کئی دوسرے حضرات سے روایت کی۔',[1]),
 P('ان سے شعبہ، سفیان، ابو الاحوص، شریک، جریر بن عبدالحمید، ابو بکر بن عیاش، سفیان بن عیینہ اور دوسرے حضرات نے روایت کی۔ ان کے شیوخ اور ساتھیوں میں سے عمرو بن دینار نے بھی ان سے روایت کی۔',[2,5])),
part('علماء کی رائے اور وفات',
 P('کئی ائمہ نے انہیں ثقہ قرار دیا۔ امام ذہبی نے ابو ذر رضی اللہ عنہ کی ایک روایت (جو ابو بکر بن عیاش کے طریق سے ہے: جو شخص اس حال میں مرا کہ اللہ کے ساتھ کسی کو شریک نہ کرتا ہو، وہ جنت میں داخل ہوا) کو "حدیث صحیح، عالی" لکھا ہے۔',[3,9,10,11]),
 P('ایک بات نقل ہوئی ہے کہ وہ جس عورت سے نکاح کرتے وہ اکثر طلاق مانگ لیتی تھی، کیونکہ وہ بہت زیادہ استمتاع کرتے تھے؛ یہ "وقیل" (کہا گیا) کے الفاظ سے ہے، اس کی سند ہمارے سامنے نہیں۔ وہ بوڑھے ہو کر فوت ہوئے، عمر نوے سے سو کے درمیان تھی۔ ان کی وفات 130 ہجری میں ہوئی۔',[6,7]))

out=[{'replace':296,'ur':'عبد العزیز بن رفیع اسدی رحمہ اللہ','ar':'عبد العزيز بن رفيع الأسدي رحمه الله (ت ١٣٠هـ)','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (5/228–229)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/246_abdulaziz_rufay.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
