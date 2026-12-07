#!/usr/bin/env python3
"""Writes tools/salaf/bio/715_salim_isa.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1702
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
 P('شہرت: ابو عیسیٰ اور ابو محمد سلیم بن عیسیٰ بن سلیم بن عامر حنفی (ان کے آزاد کردہ غلام)، کوفی، شیخ القراء رحمہ اللہ۔ وہ امام حمزہ کے شاگرد، ان کے ہوشیار ترین ساتھی اور اقراء میں ان کے جانشین تھے۔',[0,1]),
 P('انہوں نے حمزہ اور ثوری سے روایت کی۔ ان سے ضرار بن صرد اور احمد بن حمید نے روایت کی۔ ان پر پڑھنے والوں میں خلف بزار، خلاد بن خالد، ابو عمر دوری، ابو حمدون طیب، احمد بن جبیر انطاکی، ترک حذاء اور بہت سے لوگ شامل ہیں۔',[2,3,4]))
part('اقوال اور وفات',
 P('دوری نے کہا: مجھ سے کسائی نے کہا: میں حمزہ پر پڑھ رہا تھا کہ سلیم آ گئے تو میں رک گیا۔ حمزہ نے کہا: تم ان سے ڈرتے ہو اور مجھ سے نہیں ڈرتے؟ میں نے کہا: استاد جی! اگر میں غلطی کروں تو آپ میری اصلاح کرتے ہیں، اور یہ اگر میں غلطی کروں تو مجھے عار دلائیں گے۔ (سیر میں اس روایت پر سند کا حکم مذکور نہیں۔)',[5]),
 P('کہا گیا ہے کہ سلیم نے حمزہ بن حبیب پر دس ختم پڑھے (یہ «وقیل» کے صیغے سے ہے)۔',[6]),
 P('خلف اور ہارون بن حاتم نے کہا: سلیم 188 ہجری میں فوت ہوئے۔ اور کہا گیا: 189 ہجری میں۔ دونوں اقوال مذکور ہیں، ہم ان میں ترجیح نہیں دیتے۔',[7,8]))
out=[{'replace':772,'ur':'سلیم بن عیسیٰ حنفی کوفی رحمہ اللہ','ar':'سليم بن عيسى الحنفي الكوفي رحمه الله',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/715_salim_isa.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
