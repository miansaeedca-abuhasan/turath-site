#!/usr/bin/env python3
"""Writes tools/salaf/bio/623_sibawayh.json (Siyar row 1456)."""
import sys,os,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/salaf')
from seg import row,segs
from pages import locate
R=1537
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
 P('شہرت: سیبویہ عمرو بن عثمان بن قنبر فارسی، پھر بصری رحمہ اللہ',[0]),
 P('کنیت: ابو بشر',[0]),
 P('درجہ: امام نحو، عرب کی زبان میں حجت',[0]),
 P('وفات: 180 ہجری (امام ذہبی: یہی زیادہ صحیح ہے)؛ ایک قول: 188 ہجری',[13,14]))
part('تعلیم اور مقام',
 P('انہوں نے کچھ مدت فقہ اور حدیث طلب کی، پھر عربی زبان کی طرف متوجہ ہوئے، اس میں کمال پایا اور اپنے زمانے کے لوگوں میں سردار بنے۔ انہوں نے اس فن میں اپنی بڑی کتاب لکھی جس کی بلندی تک کوئی نہیں پہنچتا۔',[1]),
 P('انہوں نے حماد بن سلمہ سے حدیث لکھوائی، اور نحو عیسیٰ بن عمر، یونس بن حبیب، خلیل اور ابو الخطاب اخفش کبیر سے لی۔',[2]),
 P('ابو زید انصاری نے کہا: سیبویہ میری مجلس میں آتے تھے، ان کے بالوں کی دو لٹیں ہوتی تھیں، اور جب کہتے: «مجھے اس نے بیان کیا جس پر مجھے اعتماد ہے» تو اس سے مراد میں ہی ہوتا تھا۔ عیشی نے کہا: ہم مسجد میں سیبویہ کے ساتھ بیٹھتے تھے، وہ خوبصورت، صاف ستھرے نوجوان تھے، ہر علم سے کچھ نہ کچھ تعلق رکھتے تھے اور کم عمری کے باوجود ہر ادب میں حصہ ڈالتے تھے۔',[9,10]),
 P('ابراہیم حربی نے کہا: انہیں سیبویہ اس لیے کہا گیا کہ ان کے دونوں رخسار دو سیبوں جیسے تھے، حسن میں بے مثال۔ کہا گیا ہے کہ ان کی گفتگو میں کچھ رکاوٹ تھی مگر قلم میں روانی تھی۔',[7,8]))
part('وفات',
 P('کہا گیا کہ وہ بتیس سال زندہ رہے اور یہ بھی کہا گیا کہ چالیس کے قریب۔ ایک قول ہے کہ وہ 180 ہجری میں فوت ہوئے اور امام ذہبی نے اسے ہی زیادہ صحیح کہا، اور ایک اور قول 188 ہجری ہے۔ برامکہ کے مجلس مناظرہ اور شیراز میں وفات کی نقل «فیما قیل» کے ساتھ آئی ہے، ہم اس پر حکم نہیں لکھتے۔',[5,11,12,13,14]))
out=[{'replace':679,'ur':'امام سیبویہ رحمہ اللہ','ar':'الإمام سيبويه رحمه الله (ت ١٨٠هـ)',
 'arabic':{'book':'sh10906','row':R,'label':'مصدر: سیر اعلام النبلاء (%d/%d)'%(vol,PG[0][1])},
 'fnlead':'نوٹ: جلد اور صفحہ نمبر آپ کی دی ہوئی کتابوں کی فائلوں کے ہیں۔','parts':parts}]
json.dump(out,open('tools/salaf/bio/623_sibawayh.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(len(p['p']) for p in parts),'paragraphs',PG[0],PG[-1])
