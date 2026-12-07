#!/usr/bin/env python3
"""Writes tools/salaf/bio/836_suri.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1911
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
 P('شہرت: امام، عابد، حافظ، حجت، فقیہ، دمشق کے مفتی، ابو عبداللہ محمد بن مبارک بن یعلیٰ صوری رحمہ اللہ۔ ان کی روایت کتب ستہ میں نقل ہوئی ہے۔',[0,7]),
 P('انہوں نے سعید بن عبد العزیز، مالک بن انس، معاویہ بن سلام، صدقہ بن خالد، اسماعیل بن عیاش، سفیان بن عیینہ اور دوسروں سے سنا۔ ان سے یحییٰ بن معین، محمد بن یحییٰ ذہلی، ابو محمد دارمی، محمد بن عوف، عباس ترقفی اور دوسروں نے روایت کی۔',[1,2])),
part('جرح و تعدیل',
 P('یحییٰ بن معین نے کہا: وہ شہر کے شیخ تھے، ابو مسہر کے بعد دمشق کو فتویٰ دیتے تھے، اور کہا: وہ سند کو یاد رکھتے ہیں۔ احمد عجلی نے کہا: ثقہ ہیں۔ ابو داؤد نے کہا: ابو مسہر کے بعد شام کے آدمی تھے۔ ابن ابی حاتم نے کہا: ثقہ تھے۔',[3,4,5,6,14])),
part('اقوال',
 P('محمد بن عباس بن درفس نے ان سے سنا: اللہ کے لیے عمل کرو، کیونکہ یہ تمہارے لیے اپنے نفس کے لیے عمل کرنے سے زیادہ نفع بخش ہے۔',[8]),
 P('انہوں نے فرمایا: اللہ سے محبت کی علامت محبوب کی نگرانی (مراقبہ) اور اس کی رضا کی جستجو ہے۔',[9]),
 P('انہوں نے فرمایا: جس نے معرفت کا دعویٰ کیا اور اس کا ہاتھ مال داروں کے برتنوں میں چرتا ہے وہ جھوٹا ہے، جس نے اپنا ہاتھ دوسرے کے پیالے میں رکھا اس کے سامنے ذلیل ہوا۔',[10]),
 P('انہوں نے فرمایا: اللہ سے ایسا ڈرو کہ تمہارا نفس اس کا ادراک نہ کر سکے، ورنہ تم اپنے دل پر آفت کو مسلط کر دو گے۔',[11])),
part('وفات',
 P('ابو زرعہ نے کہا: میں محمد بن مبارک کے جنازے میں شوال 215 ہجری میں شریک ہوا، ابو مسہر نے باب الجابیہ پر ان کی نماز جنازہ پڑھائی۔',[12])),
out=[{'replace':901,'ur':'صوری محمد بن مبارک رحمہ اللہ','ar':'الصوري محمد بن المبارك رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/836_suri.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
