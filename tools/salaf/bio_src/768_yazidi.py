#!/usr/bin/env python3
"""Writes tools/salaf/bio/768_yazidi.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1800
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
 P('شہرت: ابو محمد یحییٰ بن مبارک بن مغیرہ عدوی، بصری، نحوی، یزیدی رحمہ اللہ، قراء کے شیخ۔ امیر یزید بن منصور (مہدی کے ماموں) سے تعلق کی وجہ سے «یزیدی» کہلائے، وہ ان کے بیٹے کو ادب سکھاتے تھے۔',[0]),
 P('انہوں نے قرآن ابو عمرو مازنی پر پڑھا اور ان سے اور ابن جریج سے روایت کی۔ ان پر ابو عمر دوری اور ابو شعیب سوسی سمیت بہت سے لوگوں نے قرآن پڑھا؛ ان سے ان کے بیٹے محمد، ابو عبید اور اسحاق موصلی نے روایت کی، اور ان کے بیٹوں اور پوتے نے ابو عمرو کی قراءت ان سے روایت کی۔ قراءت میں ان کا ایک اختیار تھا مگر وہ سات قراءتوں سے باہر نہ نکلے۔',[1,2,3,4,5]),
 P('امام ذہبی نے کہا: انہوں نے مامون کو ادب سکھایا، ان کا مقام بلند ہوا؛ وہ ثقہ، عالم اور قراءت میں حجت تھے، حدیث میں زیادہ واقف نہ تھے لیکن اخباری، نحوی، علامہ اور عربی زبان میں بصیرت والے تھے۔ انہوں نے عربی ابو عمرو اور خلیل سے لی، اور «النوادر»، «المقصور والممدود»، «الشکل» اور «نحو» کی کتابیں تصنیف کیں۔',[6,7]),
 P('وہ کسائی کے ہم پلہ تھے، دونوں ایک مسجد میں لوگوں کو فائدہ دینے بیٹھتے، یزیدی مامون کو اور کسائی امین کو ادب سکھاتے تھے۔ ابو حمدون سے روایت ہے کہ ابن ابی العتاہیہ نے یزیدی سے خاص ابو عمرو بن علاء کی تقریباً دس ہزار ورقیں لکھیں۔',[8,9]))
part('وفات',
 P('امام ذہبی نے کہا: وہ 74 سال زندہ رہے اور 202 ہجری میں بغداد میں فوت ہوئے؛ اور کہا گیا ہے کہ ان کی وفات مرو میں مامون کے ساتھ ہوئی۔',[10,11]))
out=[{'replace':830,'ur':'یزیدی یحییٰ بن مبارک رحمہ اللہ','ar':'اليزيدي يحيى بن المبارك رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/768_yazidi.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
