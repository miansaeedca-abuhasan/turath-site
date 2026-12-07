#!/usr/bin/env python3
"""Writes tools/salaf/bio/733_azhar_saad.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1747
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
 P('شہرت: ابو بکر ازہر بن سعد باہلی (آزاد کردہ غلام)، بصری، سمان؛ امام، حافظ، حجت، نبیل رحمہ اللہ۔',[0]),
 P('انہوں نے سلیمان تیمی، یونس بن عبید، عبد اللہ بن عون، قرہ بن خالد اور دوسروں سے روایت کی۔ ان سے علی بن مدینی، اسحاق بن راہویہ، امام احمد، بُندار، محمد بن مثنیٰ، محمد بن یحییٰ ذہلی، احمد بن فرات، عباس دوری اور دوسروں نے روایت کی۔ ان کے ہم عصروں میں سے عبد اللہ بن مبارک نے بھی ان سے روایت کی؛ ابن عون نے وفات کے وقت ان کے لیے وصیت کی؛ وہ علم کے برتنوں میں سے تھے۔',[1,2,3]))
part('ائمہ کے اقوال اور وفات',
 P('ابو بکر بن علی مروزی نے کہا: میں نے یحییٰ بن معین کو کہتے سنا: ابن عون کے ساتھیوں میں ازہر سے بڑا عالم کوئی نہیں۔',[4]),
 P('کہا گیا ہے کہ وہ خلیفہ منصور ابو جعفر کے ساتھی تھے، اس کے خلیفہ بننے سے پہلے۔ جب وہ خلیفہ بنا تو ازہر مبارک باد دینے آئے، اس نے ہزار دینار دیے اور کہا: دوبارہ نہ آنا۔ اگلے سال وہ عیادت کے بہانے آئے تو پھر ہزار دینار ملے۔ تیسری بار آئے تو کہا کہ ایک دعا آپ سے سنی تھی اسے یاد کرنے آیا ہوں۔ منصور نے کہا: وہ قبول نہیں ہوتی، میں ہر سال دعا کرتا ہوں کہ تم میرے پاس نہ آؤ، اور تم آ جاتے ہو۔ (سیر میں یہ واقعہ «قیل» کے صیغے سے ہے اور سند کا حکم مذکور نہیں۔)',[5,6,7,8,9]),
 P('وہ 203 ہجری میں فوت ہوئے، اور ان کی عمر 94 برس تھی۔',[10]))

out=[{'replace':792,'ur':'ازہر بن سعد باہلی رحمہ اللہ','ar':'أزهر بن سعد الباهلي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/733_azhar_saad.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
