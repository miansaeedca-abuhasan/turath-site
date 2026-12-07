#!/usr/bin/env python3
"""Writes tools/salaf/bio/770_ali_bakkar.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1804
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
 P('شہرت: ابو الحسن علی بن بکار بصری، مصیصہ میں مقیم رحمہ اللہ۔ امام، ربانی، عابد، زاہد؛ ابراہیم بن ادہم کے مرید۔',[0]),
 P('انہوں نے ابن عون، محمد بن عمرو، حسین معلم، ہشام بن حسان، اوزاعی اور ایک جماعت سے روایت کی، لیکن وہ زیادہ روایت کرنے والے نہ تھے۔ ان سے ہناد بن سری، یوسف بن سعید بن مسلم، فیض بن اسحاق، سلمہ بن شبیب، برکہ بن محمد حلبی (جو واہی ہے)، عبد اللہ بن خبیق انطاکی اور دوسروں نے روایت کی۔',[1,2,3]))
part('عبادت، جہاد اور وفات',
 P('یوسف بن مسلم نے کہا: علی بن بکار اتنا روئے کہ نابینا ہو گئے، اور آنسوؤں نے ان کے رخساروں پر نشان ڈال دیا تھا۔ امام ذہبی نے کہا: وہ شہسوار، سرحد کے محافظ، مجاہد اور کثرت سے جہاد کرنے والے تھے۔',[4,5]),
 P('ان سے منقول ہے کہ انہوں نے کہا: شیطان سے ملنا مجھے اس سے زیادہ پسند ہے کہ میں حذیفہ مرعشی سے ملوں، مجھے ڈر ہے کہ میں ان کے لیے بناوٹ کروں گا اور اللہ کی نظر سے گر جاؤں گا۔ موسیٰ بن طریف نے کہا: لونڈی ان کے لیے بستر بچھاتی تو وہ اسے ہاتھ سے چھوتے اور کہتے: واللہ تو نرم ہے، واللہ تو ٹھنڈا ہے، واللہ آج رات میں تجھ پر نہیں چڑھوں گا؛ اور وہ فجر عشاء کے وضو سے پڑھتے تھے۔ (امام ذہبی نے گھوڑے کے کلام کرنے والی ایک روایت بھی ذکر کی؛ اس کی سند پر ان کا حکم یہاں مذکور نہیں، اس لیے اسے شامل نہیں کیا۔)',[7,8,9,5,6]),
 P('مطین نے کہا: وہ 207 ہجری میں فوت ہوئے۔ امام ذہبی نے کہا: علی بن بکار مصیصی صغیر دوسرا شخص ہے جو 240 ہجری کے بعد تک زندہ رہا۔',[10,11]))
out=[{'replace':833,'ur':'علی بن بکار بصری رحمہ اللہ','ar':'علي بن بكار البصري رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/770_ali_bakkar.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
