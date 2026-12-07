#!/usr/bin/env python3
"""Writes tools/salaf/bio/751_ishaq_furat.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1772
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
 P('شہرت: ابو نعیم اسحاق بن فرات بن جعد بن سلیم تجیبی (امیر معاویہ بن حدیج کے مولیٰ)، مصری رحمہ اللہ۔ امام کبیر، دیار مصر کے فقیہ اور قاضی، امام مالک کے شاگرد؛ وہ ابن قاسم سے کم نہ تھے۔ انہوں نے خود بتایا کہ ان کی پیدائش 135 ہجری میں ہوئی۔',[0,7,8]),
 P('انہوں نے حمید بن ہانی (جو ان کے سب سے قدیم شیخ ہیں)، یحییٰ بن ایوب، لیث، مالک اور ایک جماعت سے روایت کی۔ ان سے ابو الطاہر بن سرح، احمد بن عبد الرحمٰن بحشل، بحر بن نصر خولانی، محمد بن عبد اللہ بن عبد الحکم اور ایک جماعت نے روایت کی۔',[1,2]),
 P('وہ قاضیِ مصر محمد بن مسروق کی نیابت میں مصر کے قاضی رہے۔',[8]))
part('ائمہ کے اقوال اور وفات',
 P('امام شافعی سے روایت ہے کہ انہوں نے کہا: میں نے علماء کے اختلاف کو اسحاق بن فرات سے زیادہ جاننے والا کسی کو نہیں دیکھا۔ بحر بن نصر خولانی نے کہا: میں نے ابن علیہ کو کہتے سنا: تمہارے شہر میں اسحاق بن فرات کے سوا کسی کو میں نے علم اچھی طرح جاننے والا نہیں دیکھا۔',[3,4]),
 P('ابن عبد الحکم نے کہا: میں نے ان سے افضل فقیہ نہیں دیکھا۔ احمد بن سعید ہمدانی نے کہا: اسحاق بن فرات نے ہمیں «موطأ مالک» اپنے حافظے سے پڑھ کر سنائی اور میرے علم کے مطابق ایک حرف بھی نہ چھوڑا۔',[5,6]),
 P('ابو حاتم رازی سے ان کے بارے میں پوچھا گیا تو کہا: ایک شیخ ہیں، مشہور نہیں۔ ابن ذہبی نے کہا: وہ حدیث میں مشہور نہیں، البتہ فقہ کی امامت میں مشہور ہیں؛ وہ ستر سال زندہ رہے۔',[9,10]),
 P('ابو سعید بن یونس نے کہا: وہ ذی الحجہ کی دوسری تاریخ 204 ہجری کو فوت ہوئے۔ امام ذہبی نے کہا: اسی سال ان سے پہلے شافعی اور اشہب مصر میں فوت ہوئے؛ جب کسی شہر سے ایک سال میں ایسے تین فقہاء اٹھ جائیں تو اس پر نقصان ظاہر ہو جاتا ہے۔',[11,12]))
out=[{'replace':810,'ur':'اسحاق بن فرات، فقیہِ مصر رحمہ اللہ','ar':'إسحاق بن الفرات فقيه مصر رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/751_ishaq_furat.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
