#!/usr/bin/env python3
"""Tafheem ul-Islam Sharh Bulugh al-Maram (Urdu) `tafheemulislamur` — owner's `Tafheem_Ul_Islam_Sharh_Bulugh_Al_Maram_Complete_Final.json` (01-01-2027)
+ PDFs (Dar-ul-Qudas Lahore, Feb 2009).  Author Hafiz Ibn Hajar al-Asqalani; translation + commentary Maulana Muhammad Abbas Anjum Gondalvi; tahqiq Albani.
usage: python3 tools/addbook/tafheem_bulugh/build.py <json>      then: tools/order_tail.py, tools/rehash.py (git checkout data/ix), bump sw.js
Rows: 1359 hadith (id = printed number).  ur row [id, translation, "", {k: hukm + takhrij, e: sharh («§» = inner headings), t: topic title}], ar row [id, arabic].
Sections = babs (merged by kitab + number + first words), heads = 16 kitabs, intro = عرض ناشر + عرض مؤلف, ntx = kitab 1 introduction, vols = 2 (kitabs 1-6 / 7-16)."""
import json,re,sys,os,hashlib,collections
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(here,'..','muwatta'))
os.chdir(os.path.join(here,'..','..','..'))
import common
common.seg_fix=lambda t:t.replace('؁','').replace('ـ','')     # dagger alif stays (owner ruling 21-11-2026)
from common import urx,ar_clean
KEY='tafheemulislamur'
D=json.load(open(sys.argv[1],encoding='utf-8')); H=D['hadith']
assert [int(h['number'].translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789'))) for h in H]==list(range(1,1360))
UD='۰۱۲۳۴۵۶۷۸۹'
def asc(s): return s.translate({ord(c):str(i) for i,c in enumerate(UD)})
REPORT=[]
# ---------------------------------------------------------------- Quran lookup (our own quran/ar_uthmani.js)
_q=open('quran/ar_uthmani.js',encoding='utf-8').read(); _q=json.loads(_q[_q.index('QLOAD(')+6:_q.rindex(')')])[1]
def _nz(w):
    w=re.sub(r'[ً-ٰٟۖ-ۭـ‍]','',w)
    w=w.replace('ؤ','و').replace('ئ','ي').replace('ى','ي').replace('ة','ه')
    return re.sub(r'[اأإآٱء]','',w)
_QN=[_nz(w) for a in _q for w in a.split()]; _IDX=collections.defaultdict(list)
for i,w in enumerate(_QN): _IDX[w].append(i)
def qfind(ws):
    if not ws or any(not w for w in ws): return False
    for st in _IDX.get(ws[0],[]):
        if _QN[st:st+len(ws)]==ws: return True
    return False
def qwords(s): return [_nz(w) for w in re.sub(r'[،۔:؛.,]',' ',s).split()]
def quran_hit(s):
    ws=qwords(s); return len(ws)>=1 and qfind(ws)
# ---------------------------------------------------------------- ﴿…﴾ : only real verses keep them, word glosses become « »
def repair_orphans(t,n,fld):
    """a verse whose opening ﴿ was lost (printed «وَتَعَاوَنُوا …﴾ [مائده : ۲]»): the longest run of words before the lone ﴾ that is found in the Quran gets its ﴿ back."""
    out=[];dep=0;i=0
    while i<len(t):
        ch=t[i]
        if ch=='﴿': dep=1
        elif ch=='﴾':
            if dep==0:
                pre=t[:i]; toks=list(re.finditer(r'\S+',pre))[-60:]
                best=None
                for k in range(len(toks)):
                    seg=pre[toks[k].start():]
                    ws=qwords(seg)
                    if len(ws)>=3 and qfind(ws): best=toks[k].start();break
                if best is not None:
                    t=t[:best]+'﴿'+t[best:]; REPORT.append(('opening ﴿ restored',n,fld,t[best:best+50]))
                    i+=1
                else:
                    m=list(re.finditer(r'[:۔\n]\s*',pre[-400:]))
                    if m:
                        best=len(pre)-min(400,len(pre))+m[-1].end(); t=t[:best]+'﴿'+t[best:]; REPORT.append(('opening ﴿ put after the last colon (spelling differs from our Quran)',n,fld,t[best:best+50])); i+=1
                    else: REPORT.append(('LONE ﴾ NOT REPAIRED',n,fld,pre[-40:]))
            dep=0
        i+=1
    return t
def brackets(t,n,fld):
    t=repair_orphans(t,n,fld)
    def f(m):
        g=m.group(1).strip(); after=t[m.end():m.end()+6]
        rm=re.match(r'\s*\[([^\]]{2,40})\]',t[m.end():m.end()+60])
        ref=bool(rm) and re.search(r'[:：]',rm.group(1)) is not None and re.search(r'[۰-۹0-9]',rm.group(1)) is not None and not re.search(r'بخاری|مسلم|داود|ترمذی|نسائی|ماجہ|احمد|کتاب|بیہقی|دارقطنی|مالک|ابن|حاکم|طبرانی',rm.group(1))
        nw=len(g.split())
        if quran_hit(g) and (nw>=4 or (ref and nw>=1)): return '﴿'+g+'﴾'
        if ref and nw>=3: REPORT.append(('verse with reference not found in Quran (kept)',n,fld,g[:60])); return '﴿'+g+'﴾'
        return '«'+g+'»'
    return re.sub(r'﴿([^﴿﴾]*)﴾',f,t)
# ---------------------------------------------------------------- text cleaning
HAR=re.compile('[ً-ْٰ]')
LET=str.maketrans({'ک':'ك','ی':'ي','ہ':'ه','ۃ':'ة','ے':'ي','ھ':'ه','ں':'ن'})
def arshape(s): return s.translate(LET)
FUNC=set('کہ ہے ہیں کی کے کو سے میں نے اور یہ وہ تھا تھی تھے ہو ہوں گا گی گے بھی تو پر لیے لئے یعنی'.split())
def ar_spans(t):
    t=re.sub(r'﴿([^﴾]*)﴾',lambda m:'﴿'+arshape(m.group(1))+'﴾',t)
    def q(m):
        s=m.group(1)
        if len(HAR.findall(s))>=2 and not any(w in FUNC for w in re.split(r'[\s،۔:]+',s)): return '«'+arshape(s)+'»'
        return m.group(0)
    return re.sub(r'«([^»]*)»',q,t)
VS=re.compile(r'\s*(﴿[^﴾]{20,}?﴾)\s*((?:\((?:[^()]{2,40})\)|\[[^\[\]]{2,40}\])?)',re.S)
def verses(t):
    def f(m):
        v=m.group(1)
        if len(v.split())<5: return m.group(0)
        ref=re.sub(r'\s*:\s*',': ',m.group(2)) if m.group(2) else ''
        return '\n'+v+((' '+ref) if ref else '')+'\n'
    return VS.sub(f,t)
def quotes(t):
    o=[]
    for i,ch in enumerate(t):
        if ch!='"': o.append(ch);continue
        prev=t[i-1] if i else ' ';nxt=t[i+1] if i+1<len(t) else ' '
        o.append('’’' if (prev in ' \n(:،[' or i==0) and nxt not in ' \n' else '‘‘')
    return ''.join(o)
def singles(t):
    t=re.sub(r'(?<![‘’])‘([^‘’\n]{1,300}?)’(?![’])',lambda m:'\uE001'+m.group(1)+'\uE002',t) if False else t
    return t
def U(t,n=None,fld=''):
    t=t.replace('\r','')
    t=brackets(t,n,fld)
    t=re.sub(r'‘([^‘’\n“”]{1,300}?)’',lambda m:'\uE001'+m.group(1)+'\uE002',t)      # nested single quotes -> ’ … ‘
    t=verses(quotes(t))
    t=urx(t)
    t=t.replace('\uE001','’').replace('\uE002','‘')
    t=ar_spans(t)
    t=re.sub(r'[ \t]*\n[ \t]*','\n',t); t=re.sub(r'\n{2,}','\n',t)
    return t.strip()
def AR(t):
    t=ar_clean(t.replace('\r','')).replace('\n',' ')
    t=re.sub(r'\s+([\.،:؟])',r'\1',t); t=re.sub(r'\s+',' ',t).strip()
    return t
FIX={'لغوی وضاحت','مفہوم','تحقیق','راوی کا تعارف','شرح','ائمہ کا تعارف'}
def is_head(l): return l in FIX or l.startswith('خلاصہ') or l.startswith('خلاصۂ')
PATCH={823:[('ہے:) وَاللَّهُ فِى عَوْنِ','ہے: ((وَاللَّهُ فِى عَوْنِ')],       # opening «((» of the printed hadith typed as «)»
       834:[('فرمایا : لَا نِكَاحَ','فرمایا : ((لَا نِكَاحَ')]}       # opening «((» lost in the file (the closing one is there)
def sharh(sh,n):
    for a,b in PATCH.get(n,[]):
        assert a in sh,('patch missing',n,a); sh=sh.replace(a,b); REPORT.append(('patched',n,a,b))
    """-> (topic title or '', text with «§» inner headings)"""
    bl=[b.strip() for b in sh.replace('\r','').split('\n\n') if b.strip()]
    topic=''
    if bl:
        ls=bl[0].split('\n')
        if len(ls)==1 and not is_head(ls[0].strip()):
            if len(ls[0])<=110: topic=ls[0].strip(); bl=bl[1:]
            else: REPORT.append(('long first line kept as body',n,ls[0][:50]))
    out=[]
    for b in bl:
        ls=[l.strip() for l in b.split('\n') if l.strip()]
        if ls and is_head(ls[0]): out.append('§'+ls[0]); ls=ls[1:]
        out+=ls
    return topic,'\n'.join(out)
def tkj(t):
    t=t.replace('\r','').strip()
    t=re.sub(r'\s+',' ',t)
    return t.translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789'))
# ---------------------------------------------------------------- kitabs / babs
NZH=lambda s:re.sub('[ً-ْٰ]','',s)
def split_bab(b):
    """'۳۔ بَابُ X — urdu' -> (urdu, arabic)"""
    b=re.sub(r'^[۰-۹]+۔\s*','',b.strip())
    if ' — ' in b: a,u=b.split(' — ',1); return u.strip(),a.strip()
    return b,''
SEC=[];HEADS=[];row_sec={}
cur=None;lastk=None
for i,h in enumerate(H,1):
    kt=h['kitab'];kn=kt.split('۔')[0]
    if kt!=lastk:
        ku,ka=split_bab(kt)
        HEADS.append([i,ku,ka]); lastk=kt
    bb=h['bab'].strip()
    if bb:
        u,a=split_bab(bb); num=bb.split('۔')[0]; key=(kn,num,' '.join(NZH(a).split()[:3]))
    else:
        u,a=split_bab(kt); key=(kn,'','')
    if key!=cur:
        SEC.append([len(SEC)+1,u,i,i,a,kn]); cur=key
    else: SEC[-1][3]=i
SECTIONS=[[s[0],s[1],s[2],s[3],s[4]] for s in SEC]
# ---------------------------------------------------------------- rows
FM={x['title']:x['text'] for x in D['front_matter']}; EM=D['end_matter']
k1_intro=[x for x in D['front_matter'] if x['number']=='۳'][0]
# vol 1 ends with kitab 6 (Hajj): the author's closing words of the first part stand after its last hadith
last6=max(i for i,h in enumerate(H,1) if h['kitab'].startswith('۶۔'))
extra={last6:[EM[0]],len(H):[EM[1],EM[2]]}
AR_ROWS=[];UR_ROWS=[]
for i,h in enumerate(H,1):
    topic,sh=sharh(h['sharh'],i)
    for x in extra.get(i,[]):
        sh=(sh+'\n' if sh else '')+'§'+x['title']+'\n'+'\n'.join(p.strip() for p in x['text'].replace('\r','').split('\n') if p.strip())
    ur=U(h['urdu'],i,'urdu'); ar=AR(h['arabic'])
    hk=U(h['hukm'],i,'hukm') if h['hukm'].strip() else ''
    tk=tkj(h['takhrij'])
    k='\n'.join(x for x in (hk,tk) if x)
    ex={}
    if k: ex['k']=k
    if sh: ex['e']=U(sh,i,'sharh')
    if topic: ex['t']=U(topic,i,'topic')
    UR_ROWS.append([i,ur,'',ex] if ex else [i,ur]); AR_ROWS.append([i,ar])
def paras(txt): return [U(p) for p in txt.replace('\r','').split('\n') if p.strip()]
INTRO=[[t,paras(FM[t])] for t in ('عرض ناشر','عرض مؤلف')]
NT={'1':paras(k1_intro['text'])}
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
first7=next(s[0] for s in SEC if s[5]=='۷')
s=open('coll/index.js',encoding='utf-8').read(); A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
entry={"key":KEY,"ar":"تفهيم الإسلام شرح بلوغ المرام من أدلة الأحكام","ur":"تفہیم الاسلام شرح بلوغ المرام","en":"Tafheem ul-Islam — Sharh Bulugh al-Maram min Adillat al-Ahkam","langs":["ar","ur","en"],
 "sections":SECTIONS,"heads":HEADS,"count":len(H),"intro":INTRO,"parts":True,"vols":[["جلد 1",1],["جلد 2",first7]],
 "sub":{"ur":"مؤلف: حافظ ابن حجر عسقلانی — ترجمہ و شرح: مولانا محمد عباس انجم گوندلوی — تحقیق: علامہ ناصر الدین البانی","ar":"تأليف: الحافظ ابن حجر العسقلاني — ترجمة وشرح: الشيخ محمد عباس أنجم الكوندلوي — تحقيق: العلامة ناصر الدين الألباني","en":"By Hafiz Ibn Hajar al-Asqalani — Urdu translation and commentary by Maulana Muhammad Abbas Anjum Gondalvi — tahqiq by Shaykh al-Albani"},
 "author":["ibnhajar","ابن حجر العسقلاني","حافظ ابن حجر","Ibn Hajar",852],
 "trn":{"ur":"مولانا محمد عباس انجم گوندلوی","en":"Maulana Muhammad Abbas Anjum Gondalvi"},
 "pub":{"ur":"دار القدس، لاہور","ar":"دار القدس، لاهور","en":"Dar-ul-Qudas, Lahore"},"showpub":True,
 "ntx":[[1,len(SECTIONS),ntn]],
 "files":{"ar":[[a,b,n] for a,b,n,_,_ in FA],"ur":[[a,b,n] for a,b,n,_,_ in FU]}}
A=[e for e in A if e['key']!=KEY]; A.append(entry)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8')); o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
F=FA+FU+[[0,0,ntn,len(ntb.encode()),hashlib.md5(ntb.encode()).hexdigest()[:10]]]
o['groups'].append({"id":"c_"+KEY,"k":"books","n":{"ur":entry['ur'],"en":entry['en'],"ar":entry['ar']},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in F],"b":sum(x[3] for x in F)})
open('offline.json','w',encoding='utf-8').write(jd(o))
with open(os.path.join(here,'report.txt'),'w',encoding='utf-8') as f:
    f.write('rows %d sections %d heads %d\n'%(len(H),len(SECTIONS),len(HEADS)))
    for x in REPORT: f.write('  %s\n'%(x,))
print('rows',len(H),'sections',len(SECTIONS),'heads',len(HEADS),'report',len(REPORT))
print(collections.Counter(x[0] for x in REPORT))
