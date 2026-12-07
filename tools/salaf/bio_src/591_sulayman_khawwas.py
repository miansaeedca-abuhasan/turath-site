#!/usr/bin/env python3
"""Writes tools/salaf/bio/591_sulayman_khawwas.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1463
S=segs(row(R));PG=locate(S)
def fn(sg):
    ps=sorted({PG[i][1] for i in sg});runs=[]
    for p in ps:
        if runs and p==runs[-1][1]+1: runs[-1][1]=p
        else: runs.append([p,p])
    return '{{سیر اعلام النبلاء، امام ذہبی، %d/%s}}'%(PG[sg[0]][0],'، '.join(str(a) if a==b else '%d–%d'%(a,b) for a,b in runs))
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
vol=PG[0][0]
part('شخصیت کا خلاصہ',
 P('شہرت: سلیمان خواص رحمہ اللہ',[0]),
 P('درجہ: شام کے بڑے عبادت گزاروں میں سے',[0]))
part('ائمہ کے اقوال',
 P('امام ذہبی نے لکھا: سلیمان خواص شام کے بڑے عبادت گزاروں میں سے تھے۔',[0]),
 P('محمد بن یوسف فریابی نے کہا: میں ایک مجلس میں تھا جس میں امام اوزاعی، سعید بن عبد العزیز اور سلیمان خواص تھے۔ امام اوزاعی نے زاہدوں کا ذکر کیا تو فرمایا: ہم ان جیسے لوگوں سے زیادہ کی خواہش نہیں رکھتے۔',[1]),
 P('سعید نے کہا: میں نے سلیمان خواص سے بڑھ کر زاہد نہیں دیکھا، انہیں معلوم نہ تھا کہ وہ مجلس میں ہیں؛ سلیمان نے اپنا سر ڈھانپ لیا اور اٹھ کھڑے ہوئے۔ امام اوزاعی نے سعید سے کہا: تم پر افسوس! تمہیں خبر نہیں تمہارے سر سے کیا نکل رہا ہے؟ تم ہمارے ہم نشین کو اس کے منہ پر سراہ کر تکلیف دیتے ہو۔',[2,3]),
 P('امام اوزاعی نے سلیمان کے بارے میں کہا: انہیں چھوڑ دو، اگر وہ سلف میں ہوتے تو بڑے عالم ہوتے۔',[8]))
part('ان کے اقوال اور واقعات',
 P('سلیمان سے کہا گیا: لوگوں نے آپ کی شکایت کی ہے کہ آپ گزر جاتے ہیں اور سلام نہیں کرتے۔ انہوں نے کہا: اللہ کی قسم، یہ کسی فضیلت کی وجہ سے نہیں جو مجھ میں دیکھتے ہوں، میں تو گندگی کے ڈھیر جیسا ہوں، ہلاؤ تو اٹھ پڑتا ہے، اور لوگوں کے ساتھ بیٹھوں تو مجھ سے وہ بھی نکلتا ہے جو میں چاہتا ہوں اور وہ بھی جو نہیں چاہتا۔',[4,5]),
 P('کہا جاتا ہے کہ سعید بن عبد العزیز ایک رات بیروت میں ان کے گھر گئے، انہیں اندھیرے میں دیکھا، تو انہوں نے کہا: قبر کا اندھیرا اس سے زیادہ سخت ہے۔ انہوں نے انہیں درہم دیے تو واپس کر دیے اور کہا: میں نہیں چاہتا کہ اپنے آپ کو تمہارے درہموں جیسی چیز کا عادی بناؤں، پھر جب مجھے ضرورت ہو گی تو ایسی چیز کون دے گا۔ یہ واقعہ «کہا جاتا ہے» سے آیا ہے، ہم اس کی سند پر حکم نہیں لکھتے۔',[6,7]))
out=[{'replace':641,'ur':'سلیمان خواص رحمہ اللہ','ar':'سليمان الخواص رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/591_sulayman_khawwas.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
