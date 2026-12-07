#!/usr/bin/env python3
"""Writes tools/salaf/bio/821_hawdi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1893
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
 P('شہرت: امام، مجوّد، حافظ، ابو عمر حفص بن عمر بن حارث بن سخبرہ ازدی نمری بصری، حوضی کے نام سے مشہور رحمہ اللہ۔ وہ نمر بن غیمان کے موالی میں سے تھے۔',[0,5]),
 P('انہوں نے ہشام دستوائی، ابو حرہ رقاشی، واصل بن عبد الرحمٰن، شعبہ، ہمام، یزید بن ابراہیم تستری، محمد بن راشد مکحولی اور ان کے طبقے سے روایت کی۔ ان سے امام بخاری، ابو داؤد، امام نسائی ایک واسطے سے، محمد بن عبد الرحیم صاعقہ، احمد بن فرات، احمد بن داؤد مکی، اسماعیل قاضی، عبداللہ بن احمد دورقی، عثمان بن عبداللہ بن خرزاذ اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل',
 P('ابو طالب نے امام احمد بن حنبل سے نقل کیا: وہ ثبت، متقن ہیں، ان پر ایک حرف بھی نہیں لیا جاتا۔ علی بن مدینی نے کہا: اہل بصرہ ابو عمر حوضی اور عبداللہ بن رجاء کی عدالت پر متفق ہیں۔ عبید اللہ بن جریر بن جبلہ نے کہا: وہ نمر کے موالی میں سے، صاحب کتاب اور متقن تھے، میں نے ان کے سر اور داڑھی کے بال سفید دیکھے۔ ابو حاتم نے کہا: متقن، صدوق، دیہاتی اور فصیح تھے۔',[3,4,5,7])),
part('وفات',
 P('عبید اللہ بن جریر نے کہا: ان کی وفات جمادی الآخرہ 225 ہجری میں ہوئی۔',[6])),
out=[{'replace':886,'ur':'ابو عمر حوضی حفص بن عمر رحمہ اللہ','ar':'أبو عمر الحوضي حفص بن عمر رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/821_hawdi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
