#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Eleven Urdu books supplied as SQLite .db files (owner 04-12-2026; tables Book(ID,txt,fnotes) + tableOfContents(pageID,txt,headingType)).
usage (repo root): python3 tools/addbook/dbbooks/build.py <folder with the .db files>   then tools/order_tail.py, tools/rehash.py, bump sw.js
Page text = HTML spans (class ma = Arabic, mu = Urdu), \\r = line end, \\x02 = footnote mark (k-th mark <-> k-th line of fnotes).
Rows = chunks of ~3500 letters; sections = h1 headings of tableOfContents; h2 headings that appear as lines become §headings."""
import os,sys,re,json,sqlite3,html,glob
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','tazkira3'))
import common
from common import *
rep=common.rep
HK=re.compile('[ً-ٰٟۖ-ۭـ]')
def base(t):
    t=HK.sub('',t)
    for a,b in (('أ','ا'),('إ','ا'),('آ','ا'),('ٱ','ا'),('ى','ي'),('ی','ي'),('ې','ي'),('ئ','ي'),('ؤ','و'),('ک','ك'),('ہ','ه'),('ھ','ه'),('ۃ','ة'),('ء','')):
        t=t.replace(a,b)
    return re.sub('[^ء-ي]','',t)
QU=None
def quran():
    global QU
    if QU is None:
        c=sqlite3.connect(os.path.join(SRC,'cf788bb2.db'))
        QU=''.join(base(t) for (t,) in c.execute('select txt from Quran'))
    return QU
UDIG=str.maketrans('٠١٢٣٤٥٦٧٨٩','۰۱۲۳۴۵۶۷۸۹')
FEM=re.compile(r'(بنت|ازواج|مطہرات|سیدہ|اہلیہ|ام المؤمنین|ام |خدیجہ|عائشہ|فاطمہ|حفصہ|اسماء|زینب|مریم)[^\n]{0,25}$')
def glyphs(t):
    t=t.replace('ﷺ','صلی اللہ علیہ وسلم')
    t=t.replace('INDI رحمۃ اللہ علیہ E WIN E FREEDOM','INDIA WINS FREEDOM').replace('(R رحمۃ اللہ علیہW)','(RAW)')
    def rd(m):
        pre=t[max(0,m.start()-40):m.start()]
        if 'ازواج' in pre or 'مطہرات' in pre: w=' رضی اللہ عنہن '
        elif FEM.search(pre): w=' رضی اللہ عنہا '
        else: w=' رضی اللہ عنہ '
        return w
    t=re.sub('\\s*ؓ\\s*',rd,t)
    t=re.sub('\\s*ؒ\\s*',' رحمہ اللہ ',t)
    t=re.sub('\\s*ؑ\\s*',' علیہ السلام ',t)
    t=re.sub(r'(?<=[\u0600-\u06FF])\s*V(?=[\s،۔)\]]|$)',' صلی اللہ علیہ وسلم',t)
    t=re.sub(r'(?<=[\u0600-\u06FF])u(?=[\s،۔)]|$)',' علیہ السلام',t)
    t=re.sub(r'(?m)^[bf] (?=[\u0600-\u06FF])','• ',t)
    t=re.sub(r'(?<=[۰-۹0-9]) x (?=[۰-۹0-9])',' × ',t)
    t=re.sub(r' +([،۔:؛؟!)\]])',r'\1',t)
    return t
def prep(t):
    t=glyphs(t)
    t=t.replace('\u200c','').replace('\u00a0',' ')
    t=t.translate(UDIG)
    t=re.sub(r'[ \t]+',' ',t).strip()
    return sayyidna(quotes(digits(t)))
REFRE=re.compile(r'^\(?\s*([\u0600-\u06FF ]{3,25}?)\s*[:：]\s*([۰-۹0-9٠-٩][۰-۹0-9٠-٩ ,\-–/،]*)\)?$')
def arabic_run(m,stats):
    r=m.group(1).replace('\x07',' ')
    core=r.strip()
    core=re.sub(r'^[\s(（{﴿]+|[\s)）}﴾]+$','',core)
    core=re.sub(r'^[’‘"«»]+|[’‘"«»]+$','',core).strip()
    core=re.sub(r'[o]$','',core).strip()
    mr=REFRE.match(core)
    if mr: return '[%s: %s]'%(mr.group(1).strip(),mr.group(2).strip().translate(UDIG))
    b=base(core)
    if len(b)>=12 and b in quran():
        stats['verse']+=1;return '﴿'+core.strip('۔ ')+'﴾'
    stats['ar']+=1;return core
def split_notes(fn):
    out=[]
    fn=re.sub('[\x00-\x08]','',fn or '')
    for l in (fn or '').replace('\r','').split('\n'):
        m=re.match(r'\s*(\d+)\s*\t\s*(.*)',l)
        if m: out.append(m.group(2).strip())
        elif l.strip() and out: out[-1]+=' '+l.strip()
        elif l.strip(): out.append(l.strip())
    return out
def N(t): return re.sub('[^ء-ي٠-٩۰-۹a-zA-Z0-9]','',HK.sub('',t))
def build(path,KEY,meta):
    global rep
    c=sqlite3.connect(path);book=Book();stats={'verse':0,'ar':0}
    toc=c.execute('select pageID,txt,headingType from tableOfContents order by ID').fetchall()
    h1=[(p,t.strip(),k) for p,t,k in toc if k=='h1'];h2={}
    for p,t,k in toc:
        if k!='h1': h2.setdefault(p,[]).append(t.strip())
    hn1=0;started=set();unmatched=[];secparas=None;cur_title=None
    def close():
        nonlocal secparas
        if secparas is not None and secparas: book.emit(secparas)
        secparas=None
    def open_(title):
        nonlocal secparas
        close();book.sec(prep(title));secparas=[]
    pages=c.execute('select ID,txt,fnotes from Book order by ID').fetchall()
    first=pages[0][0]
    if h1 and h1[0][0]>first: open_('ابتدائی صفحات')
    carry=None  # unfinished paragraph (page ended without line end)
    for pid,txt,fn in pages:
        notes=split_notes(fn);k=0
        spans=re.findall(r"<span class='(\w+)[^']*'>(.*?)</span>",txt,re.S)
        s=''
        for cls,body in spans:
            body=re.sub('[\x01\x03-\x08]','',html.unescape(body))
            if cls.startswith('ma'):
                s+='\x05'+body.replace('\r','\x07')+'\x06'
            else: s+=body
        # footnote marks -> tokens
        def mk(m):
            nonlocal k
            k+=1
            if k<=len(notes): return '\x01%d\x02'%book.nid(prep(notes[k-1]))
            rep.append((pid,'mark without note'));return ''
        s=re.sub('\x02',mk,s) if False else s
        # (the mark char itself is \x02; use a different placeholder first)
        s=s.replace('\x02','\x08')
        def mk2(m):
            nonlocal k
            k+=1
            if k<=len(notes): return '\x01%d\x02'%book.nid(prep(notes[k-1]))
            rep.append((pid,'mark without note'));return ''
        s=re.sub('\x08',mk2,s)
        lead=[]
        for j in range(k,len(notes)):
            rep.append((pid,'note without mark -> lead line',notes[j][:40]));lead.append('\x03%d\x02'%book.nid(prep(notes[j])))
        # Arabic runs
        def ar(m):
            return arabic_run(m,stats)
        s=re.sub('\x05(.*?)\x06',lambda m:'\x05'+ar(m)+'\x06',s,flags=re.S)
        s=s.replace('\x05','').replace('\x06','').replace('\x07','\n')
        s=s.replace('\r','\n')
        ends_line=s.endswith('\n') or not s.strip()
        lines=[l for l in s.split('\n')]
        out=[]
        for idx,l in enumerate(lines):
            if l.strip()=='' : 
                if idx==0 and carry is not None and False: pass
                continue
            out.append(l)
        # continuation of previous page's paragraph
        if carry is not None and out and not s.startswith('\n'):
            out[0]=carry+' '+out[0].lstrip();carry=None
        elif carry is not None:
            secparas.append(carry);carry=None
        # section start by h1 on this page
        res=[]
        for l in out:
            tl=prep(l)
            if not tl: continue
            nl=N(tl.replace('\x01','').replace('\x02',''))
            # h1 match
            if hn1<len(h1) and h1[hn1][0]<=pid+0:
                t1=h1[hn1][1];n1=N(prep(t1))
                if nl==n1 or (len(n1)>=8 and nl.startswith(n1) and len(nl)<=len(n1)+6):
                    open_(t1);started.add(hn1);hn1+=1;res.append('§'+tl);continue
            hit=False
            for t2 in h2.get(pid,[]):
                n2=N(prep(t2))
                if n2 and (nl==n2 or (len(n2)>=8 and nl.startswith(n2) and len(nl)<=len(n2)+6)):
                    hit=True;h2[pid].remove(t2);break
            res.append(('§'+tl) if hit else tl)
            # sections whose title never matched: start at page start
        # h1 due but not matched on its page -> open before this page's text
        while hn1<len(h1) and h1[hn1][0]<=pid and hn1 not in started:
            if h1[hn1][0]<pid or True:
                # only if not matched yet (matching happens inside loop above)
                unmatched.append((pid,h1[hn1][1]))
                open_(h1[hn1][1]);res.insert(0,'§'+prep(h1[hn1][1]));started.add(hn1);hn1+=1
        if secparas is None: open_('ابتدائی صفحات')
        if res:
            # does the last line continue on the next page?
            if not ends_line: carry=res.pop()
            secparas.extend(res+lead)
        elif lead: secparas.extend(lead)
    if carry is not None: secparas.append(carry)
    close()
    for p,t in unmatched: rep.append((p,'h1 not found as a line; section opened at page start',t[:40]))
    for p,l in h2.items():
        for t in l: rep.append((p,'h2 heading not found as a line',t[:50]))
    book.write(KEY,meta)
    return stats
META={
 'haqooqmustafaur':('1d197e8a','حقوق مصطفیٰ صلی اللہ علیہ وسلم اور توہین رسالت کی شرعی سزا','حقوق مصطفیٰ صلی اللہ علیہ وسلم اور توہین رسالت کی شرعی سزا','Haqooq-e-Mustafa and the Shar‘i Punishment for Insulting the Messenger (Urdu)','محمد منیر قمر','ام القریٰ پبلی کیشنز، گوجرانوالہ'),
 'akhlaqnabviur':('97b4ff55','اخلاق نبوی کے سنہرے واقعات','اخلاق نبوی صلی اللہ علیہ وسلم کے سنہرے واقعات','Golden Incidents from the Character of the Prophet (Urdu)','عبد الماجد مجاہد','دار السلام'),
 'fazailsahabaahlbaitur':('a7f48039','فضائل صحابہ و اہل بیت رضی اللہ عنہم','فضائل صحابہ و اہل بیت رضی اللہ عنہم','Virtues of the Companions and Ahl al-Bayt (Urdu)','ڈاکٹر حافظ محمد اسحاق زاہد','مرکز الدعوۃ الجالیات'),
 'usmansallabiur':('8ec253a5','سیدنا عثمان بن عفان رضی اللہ عنہ شخصیت و کارنامے','سیدنا عثمان بن عفان رضی اللہ عنہ — شخصیت اور کارنامے','Sayyiduna Uthman ibn Affan — His Personality and Achievements (Urdu)','ڈاکٹر علی محمد محمد الصلابی؛ ترجمہ: شمیم احمد خلیل السلفی','الفرقان ٹرسٹ، خان گڑھ، پاکستان'),
 'umarsallabiur':('61cd133e','سیدنا عمر بن خطاب رضی اللہ عنہ شخصیت و کارنامے','سیدنا عمر بن خطاب رضی اللہ عنہ — شخصیت اور کارنامے','Sayyiduna Umar ibn al-Khattab — His Personality and Achievements (Urdu)','ڈاکٹر علی محمد محمد الصلابی','الفرقان ٹرسٹ، خان گڑھ، پاکستان'),
 'hassansallabiur':('7be711cd','سیدنا حسن بن علی رضی اللہ عنہما شخصیت و کارنامے','سیدنا حسن بن علی رضی اللہ عنہما — شخصیت اور کارنامے','Sayyiduna Hasan ibn Ali — His Personality and Achievements (Urdu)','ڈاکٹر علی محمد محمد الصلابی','الفرقان ٹرسٹ، خان گڑھ، پاکستان'),
 'barresagheerawwaliyaturur':('5bbf45f6','برصغیر میں اہل حدیث کی اولیات','برصغیر میں اہل حدیث کی اولیات','Firsts of the Ahl al-Hadith in the Subcontinent (Urdu)','مولانا محمد اسحاق بھٹی','دار ابی الطیب، گوجرانوالہ'),
 'darulhadithrahmaniaur':('f9b25ce8','تاریخ و تعارف مدرسہ دار الحدیث رحمانیہ دہلی','تاریخ و تعارف مدرسہ دار الحدیث رحمانیہ دہلی','History and Introduction of Madrasa Dar al-Hadith Rahmaniyya, Delhi (Urdu)','مولانا محمد اسعد اعظمی','دار ابی الطیب للنشر والتوزیع'),
 'hamaraaslafur':('5e63a28c','ہمارے اسلاف','ہمارے اسلاف','Our Forebears (Urdu)','مولانا محمد یوسف انور','دار ابی الطیب للنشر والتوزیع'),
 'ghaznawikhandanur':('478a8d8c','غزنوی خاندان','غزنوی خاندان','The Ghaznawi Family (Urdu)','عبد الرشید عراقی','امام شمس الحق ڈیانوی پبلشرز، کراچی'),
 'mubarakpuritazkiraur':('46c8eca4','تذکرہ محدث العصر علامہ محمد عبد الرحمن مبارکپوری رحمہ اللہ','تذکرہ محدث العصر علامہ محمد عبد الرحمٰن مبارکپوری رحمہ اللہ','Biography of Muhaddith al-Asr Allama Abd al-Rahman Mubarakpuri (Urdu)','عبد الرشید عراقی','دار ابی الطیب'),
}
if __name__=='__main__':
    SRC=sys.argv[1];only=sys.argv[2:] 
    out=[]
    for key,(f,ar,ur,en,au,pub) in META.items():
        if only and key not in only: continue
        p=glob.glob(os.path.join(SRC,f+'*.db'))[0]
        common.rep=rep=[]
        st=build(p,key,{"ar":ar,"ur":ur,"en":en,"sub":{"ur":au,"ar":au,"en":au},"pub":{"ur":pub,"ar":pub,"en":pub}})
        out.append('== %s %s\n'%(key,st)+'\n'.join(map(repr,rep)))
        print(key,st,rep[-1] if rep else '')
    open(os.path.join(HERE,'report.txt'),'w',encoding='utf-8').write('\n'.join(out))
