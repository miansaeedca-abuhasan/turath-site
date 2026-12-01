#!/usr/bin/env python3
"""Anwar al-Masabih sharh Mishkat al-Masabih (Urdu) `anwarmasabihur` — owner's 5 JSON volumes `Anwar_al-Masabih_Vol-1..5.json` + PDFs `Mishkat__1_..5_.pdf` (01-12-2026).
Original: al-Khatib at-Tabrizi (Mishkat al-Masabih); Urdu translation and commentary Shaykh al-Hadith Maulana Abdus-Salam Bastawi; takhrij after Albani's Hidayat ar-Ruwat;
publisher Maktaba Qudusiyya Lahore (vol 2: al-Hidayah).  Usage: python3 tools/addbook/anwar/build.py <folder with the 5 JSON files>
Rows: 6273 hadith (ids = running 1..6273; registry `an` = the book's printed numbers, 21 numbers are inside printed groups «4294-5-6-7-8» = one row).
ur row = [id, translation, "", {k: takhrij, e: sharh («توضیح»), t: heading (fasl / topic)}], ar row = [id, arabic, "", {t: arabic fasl name}]. registry `parts:true` (as Sharh as-Sunna).
Chapter texts (kitab / bab introductions) -> `ntx`; translator's front matter -> registry `intro`.  Then: python3 tools/order_tail.py ; python3 tools/rehash.py ; bump sw.js"""
import json,re,sys,os,glob,hashlib
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(here,'..','muwatta'))
os.chdir(os.path.join(here,'..','..','..'))
import common
common.seg_fix=lambda t:t.replace('؁','').replace('ـ','')     # dagger alif stays (owner ruling 21-11-2026)
from common import urx,final_clean,ar_clean
KEY='anwarmasabihur'
SRCDIR=sys.argv[1]
V={}
for n in range(1,6):
    f=[x for x in glob.glob(os.path.join(SRCDIR,'*Anwar_al-Masabih_Vol-%d.json'%n))]
    assert len(f)==1,(n,f); V[n]=json.load(open(f[0],encoding='utf-8'))
UD='۰۱۲۳۴۵۶۷۸۹'
def asc(s): return s.translate({ord(c):str(i) for i,c in enumerate(UD)})
def udig(s): return ''.join(UD[int(c)] if c.isdigit() and c in '0123456789' else c for c in s)
AD='٠١٢٣٤٥٦٧٨٩'
def adig(s): return ''.join(AD[ord(c)-0x6f0] if '۰'<=c<='۹' else (AD[int(c)] if c in '0123456789' else c) for c in s)
LET=str.maketrans({'ک':'ك','ی':'ي','ہ':'ه','ۃ':'ة','ے':'ي','ھ':'ه','ں':'ن'})
HAR=re.compile('[ً-ْٰ]')
# ---------------------------------------------------------------- patches (verified spots; every one is reported)
PATCH={(1569,'takhrij'):[('صراحت نہیں ہے۔','صراحت نہیں ہے)۔')],      # closing bracket lost by the OCR (the opening one is printed)
       (2063,'arabic'):[('((Y))','((لا))')],      # OCR read the ligature «لا» as Y (printed: لا تَصُومُوا يَوْمَ السَّبْتِ)
       (2561,'sharh'):[('ze we ذَلِکَ - مُتَّفِقٌ عَلَیْہِ','')],        # tail of the Arabic hadith line pulled into the commentary by the OCR, nothing printed
       (1741,'sharh'):[(' ۲۸ ۰ ۹ e ہو وء صہیب صہی مسکرة المصباح - ۲ ۱۲۶۰۰۰ و-- --و- و-- ہ و','')],  # end of page: OCR noise of the page border (checked on the printed page 125)
       (2992,'sharh'):[(' ܬܵܐ النبي العالم و','')]}
REPORT=[]
# Urdu words of the printed interlinear glosses that the scan/OCR mixed into the Arabic hadith line (owner 01-12-2026: removed, nothing added)
JUNK={1323:[],1713:[' قبرستان',' داؤد نسائي','اور ابن '],1979:['ما چاند '],1981:[' چاند',' شهر',' جمع',' ان ان ملاقات','فتويٰ پر '],2003:['اپنا '],2016:['لگانا مكروه محض '],2026:['پهنچا '],
2072:['مگر ان فرماتا '],2110:['ال پر '],2116:['ان بچه '],2123:['خرچه ','آج '],2124:['اپنا سر او '],2132:['ان پر '],2137:[' تحت الفاظ و حلت و دعاء ١٠٠ الف ٤٨٩٩٢ ٢٥٥٨٩ ك ١٠٠٠ كلمات ٨٦٤٣٠ حروق ١٢٢٢٨ ٣٣٥٢٠ ١٠٦٢٨ ١٦٠٧٠ ٢٠٠٨٣ ٢٦٥١٥ ٢٥٩٠٩ ١٢٢٤٠ ٤٤١٩٠ كل حرف ب اتقان ف لفظ و ان مگر حرف” لا ان و'],2139:[],
2158:['پچاس ','پر قرضه هو'],2195:['ممبر پر '],2203:['پر '],2212:['پر '],2244:['، وَ واپس ابوداؤ'],2267:['پروردگار '],2277:['لوگ رسول '],2327:['لوگ '],2333:['پروردگار فرما تا '],
2341:['لوگ '],2412:['مانگتا '],2451:['چاند '],2463:['پروردگار '],2476:['و پوجا '],2481:['مانگتا '],2494:['پاس '],2495:['پاؤ'],2500:['مانگتا'],2527:['بناؤ سنگار '],2592:['لوگ آج ',' انه محمد بن']}
def patch(t,n,fld):
    for a,b in PATCH.get((n,fld),[]):
        assert a in t,('patch missing',n,fld,a)
        t=t.replace(a,b); REPORT.append(('patched',n,fld,a,b))
    return t
# running headers of the scanned book that the OCR glued into the text («مشکوۃ المصابیح - ۲ ۱۲۲۶ …»)
HDR=re.compile(r'\s*(?:مس[کك]ر[ةۃ]|مشكورة|مسكونة|مشكوة|مشکوۃ|لشكل)\s*(?:الصباح|المصباح)(?:\s*-\s*[۰-۹]+)?(?:\s+(?:[A-Za-z]{1,6}|[۰-۹٠-٩]+|\([۰-۹]+\)|[\-–.]+))*')
def hdr(t,n,fld):
    def f(m):
        REPORT.append(('header removed',n,fld,m.group(0).strip(),'')); return ' '
    return HDR.sub(f,t)
# ---------------------------------------------------------------- scan noise of the OCR (reported, never silent)
KEEP_LATIN={'Stamach'}      # printed English word of the commentary (kept as printed)
NZ=re.compile(r'(?:[٠-٩۰-۹]{1,6}\s?-?\s?)?(?<![A-Za-z])([A-Za-z]{1,9})(?![A-Za-z])(?:\s?-?\s?[٠-٩۰-۹]{1,6}-?)?|[\u0780-\u07bf\u0700-\u074f\u0e00-\u0e7f]+')
def noise(t,n,fld):
    t2=re.sub(r'الہدایۃ\s*AlHidayah\s*','',t)
    if t2!=t: REPORT.append(('footer removed',n,fld,'الہدایۃ AlHidayah','')); t=t2
    def f(m):
        if m.group(1) in KEEP_LATIN: return m.group(0)
        REPORT.append(('noise removed',n,fld,m.group(0),'')); return ' '
    t=NZ.sub(f,t)
    t=t.replace(' ☆ ',' ۝ ')
    return re.sub(r'[ \t]{2,}',' ',t)
# ---------------------------------------------------------------- cleaning
def strip_prefix_num(t,n):
    """leading «۶۔» / «(۶۲۶۵)» that repeat the hadith number are removed (the site shows the number in front); a Mishkat number that differs stays."""
    for _ in range(3):
        m=re.match(r'^\s*\(?\s*([۰-۹0-9]+)\s*\)?\s*[۔\-–.]*\s*',t)
        if m and asc(m.group(1))==str(n) and m.end()>0 and (m.group(0).strip()):
            t=t[m.end():]
        else: break
    return t
def quotes(t):
    o=[]
    for i,ch in enumerate(t):
        if ch not in '"': o.append(ch);continue
        prev=t[i-1] if i else ' ';nxt=t[i+1] if i+1<len(t) else ' '
        o.append('’’' if (prev in ' \n(:،[' or i==0) and nxt not in ' \n' else '‘‘')
    return ''.join(o)
CORE=r'[A-Za-z]'
def arshape(s): return s.translate(LET)
FUNC=set('کہ ہے ہیں کی کے کو سے میں نے اور یہ وہ تھا تھی تھے ہو ہوں گا گی گے بھی تو پر لیے لئے یعنی'.split())
def ar_spans(t):
    """Quran verses ﴿…﴾ and vocalised Arabic quotes get Arabic letter shapes (owner rule)."""
    t=re.sub(r'﴿([^﴾]*)﴾',lambda m:'﴿'+arshape(m.group(1))+'﴾',t)
    def q(m):
        s=m.group(1)
        if len(HAR.findall(s))>=2 and not any(w in FUNC for w in re.split(r'[\s،۔:]+',s)): return '«'+arshape(s)+'»'
        return m.group(0)
    return re.sub(r'«([^»]*)»',q,t)
VS=re.compile(r'\s*(﴿[^﴾]{20,}?﴾)\s*((?:\((?:[^()]{2,40})\)|\[[^\[\]]{2,40}\])?)',re.S)
def verses(t):
    def f(m):
        v=m.group(1); words=len(v.split())
        if words<5: return m.group(0)
        return '\n'+v+((' '+m.group(2)) if m.group(2) else '')+'\n'
    return VS.sub(f,t)
def U(t,n=None,fld=''):
    t=t.replace('\r','')
    if n is not None: t=patch(t,n,fld); t=hdr(t,n,fld); t=noise(t,n,fld)
    t=verses(quotes(t))
    t=urx(t)
    t=ar_spans(t)
    t=re.sub(r'[ \t]*\n[ \t]*','\n',t); t=re.sub(r'\n{2,}','\n',t)
    return t.strip()
# final yeh / alef maqsura: vol 1 is typed with the Urdu yeh (ی); the Arabic letters of vols 2-5 tell which words end with ى (على، إلى، صلى …) and which with ي (في، النبي …)
MK=re.compile(r'[\u0621-\u064a\u066e-\u06ff][\u0621-\u06ff\u064b-\u065f\u0670]*')
def _strip(w): return re.sub('[\u064b-\u065f\u0670\u0640]','',w)
YV={}
for _n in (2,3,4,5):
    for _h in V[_n]['hadiths']:
        for w in MK.findall(_h['arabic']):
            sw=_strip(w)
            if len(sw)>1 and sw[-1] in 'ىي': YV.setdefault(sw[:-1],{'ى':0,'ي':0})[sw[-1]]+=1
YUNK={}
MAQ={'عیس','یر','یلق','الیسر','ندام','موس','یحی','الاخر','الأخر','اخر','أخر','الحسن','الوثق','تعال','سو','هد','الهد','التقو','القرب','المنته','الاول','الأول','أول','اول','مصطف','الدنی'}
MAQ.discard('الدنی')
MAQ|={'فغو','اہتد','وألق','انتہ','یہو','تمن','ویتمن','بالحسن','وشق','واتق','ویصل','یبق','وتشتہ','ہد','الہد','سو','التقو','أبتغ'.replace('غ','غ')}
MAQ.discard('أبتغ')
def fixyeh(t):
    def f(m):
        w=m.group(0); sw=_strip(w)
        if not sw.endswith('ی') or len(sw)<2: return w
        base=sw[:-1]; d=YV.get(base)
        if d: ch='ى' if d['ى']>d['ي'] else 'ي'
        elif base in MAQ: ch='ى'
        else: ch='ي'; YUNK[sw]=YUNK.get(sw,0)+1
        i=w.rindex('ی'); return w[:i]+ch+w[i+1:]
    return MK.sub(f,t)
def AR(t,n):
    t=t.replace('\r','')
    t=patch(t,n,'arabic'); t=hdr(t,n,'arabic'); t=noise(t,n,'arabic')
    t=re.sub(r'^\s*\(\s*[۰-۹0-9]+\s*\)\s*','',t)
    t=ar_clean(t).replace('\n',' ')
    t=fixyeh(t); t=t.translate(LET); t=adig(t)
    t=t.replace('۔','.')
    for j in JUNK.get(n,[]):
        if j in t: t=t.replace(j,'',1); REPORT.append(('urdu gloss removed',n,j))
        else: REPORT.append(('JUNK NOT FOUND',n,j))
    t=re.sub(r'\s+([\.،:؟])',r'\1',t); t=re.sub(r'\s+',' ',t).strip()
    if t and not re.search(r'[\.:؟»\)\]]$',t): t+='.'
    return t
def tkj(t,n):
    t=t.replace('\r','')
    t=patch(t,n,'takhrij'); t=hdr(t,n,'takhrij'); t=noise(t,n,'takhrij')
    end=None
    # leading numbers: «۶۔ ۶ -» / «۴۲۹۴-۵-۶-۷-۸ -» / «۵۳۷۵-۷۶ -»
    for _ in range(3):
        m=re.match(r'^\s*([۰-۹]+(?:\s*[-–،]\s*[۰-۹]+)*)\s*[۔\-–]\s*',t)
        if not m: break
        toks=[asc(x) for x in re.split(r'\s*[-–،]\s*',m.group(1).strip())]
        if toks[0]!=str(n): break
        if len(toks)>1:
            last=toks[-1]; first=toks[0]
            end=int(last) if len(last)>=len(first) else int(first[:len(first)-len(last)]+last)
        t=t[m.end():]
    t=U(t)
    return t,end
# ---------------------------------------------------------------- hadith + sections
FASL={'الاول':('الْفَصْلُ الْأَوَّلُ','پہلی فصل'),'الثاني':('الْفَصْلُ الثَّانِي','دوسری فصل'),'الثالث':('الْفَصْلُ الثَّالِثُ','تیسری فصل')}
def nrmk(s): return re.sub(r'[ً-ْٰـ]','',s).replace('أ','ا').replace('إ','ا').replace('ى','ي')
def fasl_key(s):
    s=nrmk(s)
    if '۳' in s or s.strip()=='۳': return 'الثالث'
    for k in ('الاول','الثاني','الثالث'):
        if k in s: return k
    return None
H=[]
for n in range(1,6):
    for h in V[n]['hadiths']:
        h=dict(h); h['_v']=n; h['_n']=int(h['number']); H.append(h)
assert [h['_n'] for h in H]==sorted(h['_n'] for h in H)
# sections from the kitabs lists
SEC=[];HEADS=[];NTX={}
def split_title(b):
    for sep in (' — ',' / '):
        if sep in b:
            a,u=b.split(sep,1)
            a=a.strip();u=u.strip()
            if a in('باب','بَابٌ','بَابُ'): a=''
            return (u or a),(a if u else '')
    return b.strip(),''
row_of={h['_n']:i+1 for i,h in enumerate(H)}
def row_ge(num):
    for h in H:
        if h['_n']>=num: return row_of[h['_n']]
    raise Exception(num)
# hadith 1 stands before the first kitab (Umar's niyyat)
sec_of_hadith={}
secs=[]  # (title,ar,lo,hi,vol,kitabKey)
intro_sec={}
t1=H[0]['bab'].strip()
secs.append([t1,'',1,1,1,'__pre'])
cur_kitab=None
for n in range(1,6):
    for k in V[n]['kitabs']:
        for bi,b in enumerate(k['babs']):
            ti,ar=split_title(b['bab'])
            lo,hi=b['hadith_range']
            secs.append([ti,ar,lo,hi,n,k['kitab'],bi==0,k])
            if b.get('intro'): intro_sec.setdefault(len(secs),[]).append(b['intro'])
            if bi==0 and k.get('kitab_intro'): intro_sec.setdefault(len(secs),[]).append(k['kitab_intro'])
# coverage check
cov=[]
for s in secs: cov+=[x for x in range(s[2],s[3]+1)]
nums=[h['_n'] for h in H]
assert sorted(set(cov))==sorted(cov)
assert set(nums)<=set(cov),('hadith outside sections',sorted(set(nums)-set(cov))[:10])
# print missing numbers (inside sections but no hadith) for the report
MISSING=[x for x in sorted(set(cov)) if x not in set(nums)]
SECROWS=[]
for i,s in enumerate(secs,1):
    rows=[row_of[x] for x in range(s[2],s[3]+1) if x in row_of]
    s.append(rows); SECROWS.append((rows[0],rows[-1]))
assert all(SECROWS[i][0]==SECROWS[i-1][1]+1 for i in range(1,len(SECROWS))),'sections must tile the rows'
assert SECROWS[0][0]==1 and SECROWS[-1][1]==len(H)
for i,s in enumerate(secs,1):
    for r in range(SECROWS[i-1][0],SECROWS[i-1][1]+1): sec_of_hadith[r]=i
# kitab headings (continued kitab of vol 4 gets no new heading)
seen=None
for i,s in enumerate(secs,1):
    if s[5]=='__pre': continue
    k=s[7]
    if k['kitab']!=seen:
        ku=k.get('kitab_urdu') or ''
        HEADS.append([SECROWS[i-1][0], ku or k['kitab'], k['kitab'] if ku else ''])
        seen=k['kitab']
HEADS[0][0]=1
SECTIONS=[[i,s[0],SECROWS[i-1][0],SECROWS[i-1][1],s[1]] for i,s in enumerate(secs,1)]
# ---------------------------------------------------------------- fehrist headings (glued topics of vol 3)
def fehrist_titles(x,out):
    if isinstance(x,dict):
        if isinstance(x.get('title'),str): out.add(x['title'].strip())
        for v in x.values(): fehrist_titles(v,out)
    elif isinstance(x,list):
        for v in x: fehrist_titles(v,out)
FT=set(); fehrist_titles(V[3]['fehrist'],FT)
FT={t for t in FT if len(t)>=15 and 'رضی اللہ' not in t and not t.startswith(('الْفَصْلُ','اَلْفَصْلُ','باب','بَاب'))}
FTS=sorted(FT,key=len,reverse=True)
# ---------------------------------------------------------------- rows
AR_ROWS=[];UR_ROWS=[];AN={};GROUP={}
last_fasl={};last_topic=None
notes_by_row={}
# translator notes of vol 1 (page based: after the last hadith that starts on/before the page)
def row_for_page(vol,page):
    c=[h for h in H if h['_v']==vol and int(h['page_start'])<=page]
    return row_of[c[-1]['_n']]
for nt in V[1]['notes']:
    r=row_for_page(1,nt['page'])
    txt=nt['text'].strip()
    lines=txt.split('\n')
    if nt.get('title') and not txt.startswith(nt['title']): lines=[nt['title']]+lines
    notes_by_row.setdefault(r,[]).append(('\n'.join(lines),nt))
# appendix of vol 5 (Ahl-e-Badr) after hadith 6265
ap=V[5]['appendix']
al=[ap['title'],ap['title_urdu']]
for x in ap['names']:
    al.append('%s۔ %s%s'%(udig(str(x['n'])),x['name'],(' — '+x['note']) if x.get('note') else ''))
if ap.get('closing_note'): al.append(ap['closing_note'])
notes_by_row.setdefault(row_of[ap['after_hadith']],[]).append(('\n'.join(al),None))
topics_report=[];glued=[]
for i,h in enumerate(H,1):
    n=h['_n'];v=h['_v']
    # --- headings
    parts=[p.strip() for p in re.split(r'\s+[—]\s+',h['bab'])]
    fi=[j for j,p in enumerate(parts) if nrmk(p).startswith('الفصل')]
    fasl=None;topic=None
    if fi:
        j=fi[0]; fasl=fasl_key(parts[j])
        k=j+1
        if k<len(parts) and parts[k].endswith('فصل'): k+=1
        topic=' — '.join(parts[k:]).strip() or None
    elif len(parts)==1 and not parts[0].startswith(('بَاب','باب','كِتَاب','كتاب')) and v==1 and not h.get('kitab'):
        topic=parts[0]
    if h.get('fasl'):
        fk=fasl_key(h['fasl'])
        if fk: fasl=fk
    if h.get('topic') and not topic: topic=h['topic'].strip()
    u=h['urdu']
    if '\n' in u:
        first,rest=u.split('\n',1)
        if len(first)<110 and not first.rstrip().endswith('۔') and len(rest)>40 and not re.match(r'^\s*[۰-۹]+\s*۔',first):
            if not topic: topic=first.strip()
            u=rest
    elif v==3 and not topic:
        for t in FTS:
            if u.startswith(t) and (len(u)>len(t) and u[len(t)] in ' \n'):
                topic=t; u=u[len(t):].lstrip(); glued.append((n,t)); break
    sid=sec_of_hadith[i]
    ft=None
    if fasl and last_fasl.get(sid)!=fasl:
        last_fasl[sid]=fasl; ft=FASL[fasl]
    tt=None
    if topic and topic!=last_topic: tt=topic; last_topic=topic
    t_ur=' — '.join(x for x in ((ft[1] if ft else None),tt) if x)
    # --- text
    u=strip_prefix_num(u,n)
    ur=U(u,n,'urdu')
    ar=AR(h['arabic'],n)
    tk,end=tkj(h['takhrij'],n)
    sh=h.get('sharh','').strip()
    for add,_ in notes_by_row.get(i,[]): sh=(sh+'\n' if sh else '')+add
    e=U(sh,n,'sharh') if sh else ''
    if end and end>n: GROUP[i]=(n,end)
    ex={}
    if tk: ex['k']=tk
    if e: ex['e']=e
    if t_ur: ex['t']=t_ur
    UR_ROWS.append([i,ur,'',ex] if ex else [i,ur])
    ar_ex={'t':ft[0]} if ft else None
    AR_ROWS.append([i,ar,'',ar_ex] if ar_ex else [i,ar])
    AN[i]=n
# gaps explained by printed groups
covered=set()
for i,(a,b) in GROUP.items(): covered|=set(range(a+1,b+1))
unexpl=[x for x in MISSING if x not in covered and x!=0]
# ---------------------------------------------------------------- registry `an`: runs where printed number - row id is constant
runs=[];start=1
for i in range(2,len(H)+2):
    if i==len(H)+1 or AN[i]-i!=AN[start]-start:
        runs.append([start,AN[start],i-start]); start=i
AN_REG={'_r':runs}
for i,(a,b) in GROUP.items(): AN_REG[str(i)]='%d-%d'%(a,b)
# ---------------------------------------------------------------- chapter texts (kitab / bab introductions)
NT={}
def addnt(sid,txt):
    txt=txt.strip()
    if not txt: return
    L=NT.setdefault(str(sid),[])
    for p in U(txt).split('\n'):
        p=p.strip()
        if p and p not in L: L.append(p)
for sid,L in intro_sec.items():
    for t in L: addnt(sid,t)
for i,h in enumerate(H,1):
    sid=sec_of_hadith[i]
    for k in ('kitab_intro','bab_intro'):
        if h.get(k): addnt(sid,h[k])
# ---------------------------------------------------------------- front matter -> registry intro
fm=V[1]['front_matter']
INTRO=[]
def paras(txt): return [p.strip() for p in txt.replace('\r','').split('\n') if p.strip()]
for key in ('arz_nashir','autobiography','muqaddima'):
    L=paras(fm[key])
    INTRO.append([L[0],[U(p) if key!='muqaddima' else arshape(ar_clean(p)).translate(LET) for p in L[1:]]])
# ---------------------------------------------------------------- write files
def jd(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
for f in os.listdir('coll'):
    if f.startswith(KEY+'_'): os.remove('coll/'+f)
def write(l,rows):
    files=[];cur=[];size=0
    def fl():
        nonlocal cur,size
        if not cur: return
        body='COLLDATA("%s","%s",%s)'%(KEY,l,jd(cur)); hh=hashlib.md5(body.encode()).hexdigest()[:6]; nm=f'{KEY}_{l}_{len(files)+1}_{hh}.js'
        open('coll/'+nm,'w',encoding='utf-8').write(body); files.append([cur[0][0],cur[-1][0],nm,len(body.encode()),hashlib.md5(body.encode()).hexdigest()[:10]]); cur=[];size=0
    for r in rows:
        cur.append(r); size+=len(jd(r))
        if size>150000: fl()
    fl(); return files
FA=write('ar',AR_ROWS);FU=write('ur',UR_ROWS)
ntb='COLLNT("%s",%s)'%(KEY,jd(NT));nh=hashlib.md5(ntb.encode()).hexdigest()[:6];ntn=f'{KEY}_nt_1_{nh}.js'
open('coll/'+ntn,'w',encoding='utf-8').write(ntb)
# volume tabs: first section of each volume
vols=[]
for n in range(1,6):
    first=next(i for i,s in enumerate(secs,1) if s[4]==n)
    vols.append(['جلد %d'%n,first])
s=open('coll/index.js',encoding='utf-8').read(); A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
entry={"key":KEY,"ar":"أنوار المصابيح شرح مشكاة المصابيح (الترجمة الأردية)","ur":"انوار المصابیح شرح مشکوٰۃ المصابیح (اردو ترجمہ و تشریح)","en":"Anwar al-Masabih — Urdu translation and commentary on Mishkat al-Masabih","langs":["ar","ur"],
 "sections":SECTIONS,"heads":HEADS,"count":len(H),"intro":INTRO,"an":AN_REG,"parts":True,"vols":vols,
 "sub":{"ur":"مؤلف: ولی الدین الخطیب التبریزی — ترجمہ و تشریح: شیخ الحدیث مولانا عبدالسلام بستوی","ar":"تأليف: ولي الدين الخطيب التبريزي — ترجمة وشرح: الشيخ عبد السلام البستوي","en":"By al-Khatib at-Tabrizi — Urdu translation and commentary by Shaykh al-Hadith Maulana Abdus-Salam Bastawi"},
 "author":["tabrizi","الخطيب التبريزي","خطیب تبریزی","At-Tabrizi",741],
 "trn":{"ur":"مولانا عبدالسلام بستوی","en":"Maulana Abdus-Salam Bastawi"},
 "pub":{"ur":"مکتبہ قدوسیہ، لاہور","ar":"مكتبة قدوسية، لاهور","en":"Maktaba Qudusiyya, Lahore"},"showpub":True,
 "ntx":[[1,len(SECTIONS),ntn]],
 "files":{"ar":[[a,b,n] for a,b,n,_,_ in FA],"ur":[[a,b,n] for a,b,n,_,_ in FU]}}
A=[e for e in A if e['key']!=KEY]; A.append(entry)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8')); o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
F=FA+FU+[[0,0,ntn,len(ntb.encode()),hashlib.md5(ntb.encode()).hexdigest()[:10]]]
o['groups'].append({"id":"c_"+KEY,"k":"books","n":{"ur":entry['ur'],"en":entry['en'],"ar":entry['ar']},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in F],"b":sum(x[3] for x in F)})
open('offline.json','w',encoding='utf-8').write(jd(o))
# ---------------------------------------------------------------- report
lat=[]
for r in UR_ROWS+AR_ROWS:
    txt=r[1]+(' '+' '.join(str(v) for v in r[3].values()) if len(r)>3 else '')
    for m in re.finditer(r'[A-Za-zހ-޿܀-ݏ฀-๿☆]+',txt):
        lat.append((r[0],AN[r[0]],m.group(0),txt[max(0,m.start()-25):m.end()+25].replace('\n',' ')))
with open(os.path.join(here,'report.txt'),'w',encoding='utf-8') as f:
    f.write('hadith rows %d, sections %d, kitab headings %d\n'%(len(H),len(SECTIONS),len(HEADS)))
    f.write('numbers inside sections without a row (%d): %s\n'%(len(MISSING),MISSING))
    f.write('explained by printed groups: %s\nNOT explained: %s\n'%(sorted(covered&set(MISSING)),unexpl))
    f.write('groups: %s\n'%{AN[i]:b for i,(a,b) in GROUP.items()})
    f.write('glued headings split from the translation (vol 3): %d\n'%len(glued))
    for g in glued: f.write('  %s | %s\n'%g)
    f.write('\nREPORT (patches / removed running headers):\n')
    for x in REPORT: f.write('  %s\n'%(x,))
    f.write('\nremaining Latin / odd letters (%d):\n'%len(lat))
    for x in lat: f.write('  row %d (no. %d) %r | %s\n'%x)
open(os.path.join(here,'report.txt'),'a',encoding='utf-8').write('\nfinal-yeh words of vol 1 not found in vols 2-5 (set to ي): %s\n'%sorted(YUNK.items(),key=lambda x:-x[1])[:80])
print('rows',len(H),'sections',len(SECTIONS),'heads',len(HEADS),'ntx sections',len(NT),'groups',len(GROUP),'unexplained gaps',unexpl,'latin',len(lat))
