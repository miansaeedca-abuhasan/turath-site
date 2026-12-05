#!/usr/bin/env python3
"""Writes tools/salaf/bio/359_amr_abi_amr.json (Siyar row 1122)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1133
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
 P('عمرو بن ابی عمرو، ابو عثمان مدنی رحمہ اللہ، مطلب بن عبداللہ بن حنطب مخزومی کے آزاد کردہ تھے۔ امام ذہبی نے انہیں فقیہ لکھا ہے۔ ان کے والد کا نام میسرہ تھا۔',[0,6]),
 P('انہوں نے انس بن مالک، ابو سعید مقبری، سعید بن جبیر، عکرمہ اور اعرج سے روایت کی۔ ان سے مالک، محمد بن جعفر، ان کے بھائی اسماعیل بن جعفر، عبدالعزیز درا وردی، عبدالرحمن بن ابی الزناد اور دوسروں نے روایت کی۔',[1,2]))
part('اہل علم کی رائے',
 P('ابو حاتم نے کہا: ان میں کوئی حرج نہیں۔ احمد نے کہا: ان میں کوئی حرج نہیں۔ ابن معین نے کہا: وہ حجت نہیں۔ ابو داؤد نے کہا: وہ ایسے مضبوط نہیں۔',[3,4,5,7]))
out=[{'replace':409,'ur':'عمرو بن ابی عمرو مدنی رحمہ اللہ','ar':'عمرو بن أبي عمرو المدني رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/118–119)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/359_amr_abi_amr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
