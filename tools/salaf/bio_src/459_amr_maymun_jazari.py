#!/usr/bin/env python3
"""Writes tools/salaf/bio/459_amr_maymun_jazari.json (Siyar row 1249)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1249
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
 P('عمرو بن میمون بن مہران جزری، ابو عبداللہ رحمہ اللہ۔ امام ذہبی نے انہیں امام، حافظ اور فقیہ لکھا ہے۔',[0]),
 P('انہوں نے اپنے والد، سلیمان بن یسار، عمر بن عبدالعزیز اور مکحول سے حدیث بیان کی۔ ان سے ثوری، عباد بن عوام، ابن مبارک، ابو معاویہ، بشر بن مفضل، یزید بن ہارون، محمد بن بشر اور دیگر نے روایت کی۔',[1,2]))
part('علم کی طلب اور ان کا قول',
 P('وہ کہا کرتے تھے: اگر مجھے معلوم ہو جائے کہ یمن میں سنت کا ایک حرف مجھ سے رہ گیا ہے تو میں وہاں ضرور جاؤں۔',[3]),
 P('امام ذہبی نے لکھا: یہ دعویٰ ان کے علم کی وسعت پر دلالت کرتا ہے۔',[4]))
part('بے نیازی کا واقعہ',
 P('ابو الحسن میمونی نے کہا: مجھے میرے والد نے بتایا: جب میں نے منصور کے ہاں اپنے چچا عمرو بن میمون کا مقام دیکھا تو ان سے کہا: کاش آپ امیر المومنین سے کوئی جاگیر مانگ لیتے۔ وہ خاموش رہے؛ میں نے اصرار کیا تو کہنے لگے: بیٹے! تم مجھ سے وہ چیز مانگنے کو کہہ رہے ہو جس کی پیشکش وہ خود کئی بار مجھ سے کر چکے ہیں، اور میں نے (قبول) نہیں کیا۔ ہم اس سند پر حکم نہیں لکھتے۔',[5,6]))
part('ائمہ کے اقوال',
 P('یحییٰ بن معین اور دوسروں نے کہا: عمرو بن میمون ثقہ ہیں۔',[7]),
 P('میمونی نے کہا: میں نے اپنے والد کو عمرو بن میمون کی قرآن اور نحو کی معرفت بیان کرتے سنا، اور میں نے انہیں کبھی کسی کی غیبت کرتے نہیں دیکھا۔',[8]))
part('وفات',
 P('ہلال بن علاء نے کہا: عمرو رقہ میں فوت ہوئے، اور وہ حصن مسلمہ میں تعلیم دیتے تھے۔',[9]),
 P('واقدی، خلیفہ اور ابو عبید نے کہا: وہ 145 ہجری میں فوت ہوئے۔',[10]))
out=[{'replace':509,'ur':'عمرو بن میمون جزری رحمہ اللہ','ar':'عمرو بن ميمون الجزري رحمه الله','arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (6/346–347)'},'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/459_amr_maymun_jazari.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(parts),sum(len(p['p']) for p in parts))
