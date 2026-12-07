#!/usr/bin/env python3
"""Writes tools/salaf/bio/787_idris_yahya.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1833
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
 P('شہرت: امام، قدوہ، زاہد، مصر کے شیخ، ابو عمرو اموی (ان کے موالی میں سے)، مصری، «خولانی» کے نام سے معروف رحمہ اللہ۔ انہیں بشر حافی سے ان کے فضل اور عبادت میں تشبیہ دی جاتی تھی۔',[0]),
 P('انہوں نے حیوہ بن شریح، رجاء بن ابی عطاء، بکر بن مضر اور حرملہ کبیر سے روایت کی، اور ان سے ابو الطاہر بن سرح، یونس بن عبد الاعلیٰ، سعید بن اسد بن موسیٰ اور حرملہ بن یحییٰ نے روایت کی۔',[1,2])),
part('علماء کے اقوال اور وفات',
 P('یونس نے کہا: میں نے صوفیہ میں ان کے سوا کوئی عقل مند نہیں دیکھا۔ ابو عمر کندی نے کہا: وہ اپنے زمانے والوں میں سب سے افضل اور سب سے بڑے مرتبے والے تھے۔ ابو زرعہ نے کہا: صدوق، صالح، افاضل مسلمین میں سے۔',[3,4,5]),
 P('امام ذہبی نے کہا: حاکم نے ان کی حدیث کو صحیح کہا۔ وہ 211 ہجری میں فوت ہوئے۔',[6,7])),
out=[{'replace':850,'ur':'ادریس بن یحییٰ خولانی رحمہ اللہ','ar':'إدريس بن يحيى الخولاني رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/787_idris_yahya.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
