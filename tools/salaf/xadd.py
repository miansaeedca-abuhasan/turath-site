"""xadd.py helper: add extra-source paragraphs to an already built bio.
add(sec, heading, [(urdu_paragraph, bookkey, row_or_rows)], ...) : footnote = book name + volume/page from coll/pg
"""
import json,glob,sys
sys.path.insert(0,'tools/salaf')
from pgrow import load,lab
NAMES={'safwa':'صفۃ الصفوۃ، امام ابن الجوزی','mashahir':'مشاہیر علماء الامصار، امام ابن حبان','tabari':'تاریخ الطبری، امام ابن جریر طبری','sh12288':'الاستیعاب، امام ابن عبد البر','sh10490':'معرفۃ الصحابہ، ابو نعیم اصبہانی','sh21481':'معرفۃ الصحابہ، ابن مندہ','sh23100':'معجم الصحابہ، امام بغوی','sh13178':'معجم الصحابہ، ابن قانع','sh10906':'سیر اعلام النبلاء، امام ذہبی','sh146':'الطبقات الکبریٰ، امام ابن سعد','sh10495':'حلیۃ الاولیاء، ابو نعیم اصبہانی','sh71':'تاریخ دمشق، امام ابن عساکر','sh12397':'تاریخ الاسلام، امام ذہبی','sh9767':'الاصابہ، حافظ ابن حجر','sh23764':'تاریخ بغداد، خطیب بغدادی','sh1692':'میزان الاعتدال، امام ذہبی','sh4445':'البدایہ والنہایہ، حافظ ابن کثیر','sh2170':'الجرح والتعدیل، امام ابن ابی حاتم','sh1290':'تہذیب التہذیب، حافظ ابن حجر','sh2171':'الکاشف، امام ذہبی','sh9170':'الثقات، امام عجلی','sh149213':'تذہیب تہذیب الکمال، امام ذہبی','sh5885':'الطبقات، امام نسائی','sh1714':'تاریخ اصبہان، ابو نعیم اصبہانی','sh11077':'تاریخ جرجان، حمزہ سہمی','sh12288':'الاستیعاب، حافظ ابن عبد البر','sh1110':'اسد الغابہ، امام ابن اثیر','sh21481':'معرفۃ الصحابہ، امام ابن مندہ','sh10490':'معرفۃ الصحابہ، ابو نعیم اصبہانی','sh13041':'الضعفاء الکبیر، امام عقیلی','sh12579':'الکامل فی ضعفاء الرجال، امام ابن عدی','sh36357':'لسان المیزان، حافظ ابن حجر','sh1893':'تعجیل المنفعہ، حافظ ابن حجر','sh5836':'المغنی فی الضعفاء، امام ذہبی','sh3508':'تاریخ ابن معین (روایت دوری)','sh148':'تاریخ ابن معین (روایت دارمی)','sh101':'تاریخ ابن معین (روایت ابن محرز)','sh1440':'التاریخ الکبیر، امام ابن ابی خیثمہ','sh8477':'التاریخ الکبیر، امام ابن ابی خیثمہ','sh2331':'العلل و معرفۃ الرجال، امام احمد','sh8274':'طبقات ابو عروبہ حرانی','sh12993':'الارشاد، امام خلیلی','sh96228':'التکمیل، حافظ ابن کثیر','sh20881':'الجامع لعلوم الامام احمد (الرجال)','sh5881':'ذکر اسماء التابعین، امام دارقطنی','sh5782':'التاریخ الاوسط، امام بخاری'}
_PG={}
def pg(key,rows):
    if isinstance(rows,str):return rows
    if key not in _PG:_PG[key]=load(key)
    m,multi=_PG[key]
    rows=[rows] if isinstance(rows,int) else rows
    ps=[]
    for r in rows:
        n=r+1
        while n<r+6 and n not in m:n+=1
        a=lab(m[r]) if r in m else None;b=lab(m[n]) if n in m else a
        if a is None:continue
        ps.append((a,b))
    if not ps:return None
    a=ps[0][0];b=ps[-1][1]
    if b is None or b<a:b=a
    if a[0]!=b[0]:b=a
    pages=str(a[1]) if a[1]==b[1] else '%d–%d'%(a[1],b[1])
    return '%d/%s'%(a[0],pages) if multi or a[0] else pages
def find(sec):
    for f in glob.glob('tools/salaf/bio/*.json'):
        try:
            if any(b.get('replace')==sec for b in json.load(open(f,encoding='utf8'))):return f
        except Exception: pass
    raise SystemExit('no bio for %d'%sec)
def add(sec,heading,items,pos=None):
    f=find(sec)
    d=json.load(open(f,encoding='utf8'));ps=d[0]['parts']
    new=[]
    for t,key,rows in items:
        p=pg(key,rows)
        assert p,(key,rows)
        new.append(t.rstrip()+'{{%s، %s}}'%(NAMES[key],p))
    for p in ps:
        if p['h']==heading:
            p['p']=p['p']+new if pos is None else p['p'][:pos]+new+p['p'][pos:];break
    else:
        ps.append({'h':heading,'p':new}) if pos is None else ps.insert(pos,{'h':heading,'p':new})
    json.dump(d,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(sec,'+',len(new))
