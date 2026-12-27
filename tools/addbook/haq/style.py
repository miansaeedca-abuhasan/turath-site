#!/usr/bin/env python3
"""Al-Haq as-Sarih: bring the owner's files to the site's style (owner 26-12-2026).
 * Quran verses: ﴿ vocalized Uthmani text taken from the site's own Quran ﴾ [سورۃ: آیت]   (found word by word, never guessed)
 * other Arabic inside Urdu text: «⁠…» (U+2060 after « = Arabic font), Arabic letter shapes, no parentheses around it
 * Arabic-shaped honorifics inside Urdu text -> the Urdu spelling (صلی اللہ علیہ وسلم …)
 * quotes: ’’ ‘‘ for Urdu speech, « » only for Arabic
Used by haqload.py for every text field of both languages.  Statistics in `ST`."""
import re,json,collections,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','..','qenc'))
import arlib
ROOT=os.path.join(os.path.dirname(__file__),'..','..','..')
ST=collections.Counter()
# ---------------------------------------------------------------- the Quran of the site
_q=open(os.path.join(ROOT,'quran/ar_uthmani.js'),encoding='utf8').read()
AYAT=json.loads(re.search(r'\["ar_uthmani",(\[.*\])\]',_q,re.S).group(1))
_m=open(os.path.join(ROOT,'quran/meta.js'),encoding='utf8').read()
SUR=json.loads(re.search(r'"surahs":(\[\[.*?\]\]),"juz"',_m).group(1))
SNAME=[x[1].replace('ة','ۃ').replace('ي','ی').replace('ى','ی') for x in SUR]
SAYC=[x[4] for x in SUR]
AY2SA=[]
for i,c in enumerate(SAYC):
    for a in range(1,c+1):AY2SA.append((i+1,a))
assert len(AY2SA)==len(AYAT)==6236
DG=str.maketrans('0123456789٠١٢٣٤٥٦٧٨٩','۰۱۲۳۴۵۶۷۸۹۰۱۲۳۴۵۶۷۸۹')
def ud(n):return str(n).translate(DG)
def aind(n):return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
def toint(s):return int(s.translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩','01234567890123456789')))
STRIP=re.compile('[\u064B-\u065F\u0670\u0640\u06D6-\u06ED\u08D3-\u08FF]')
def nw(w):
    w=w.replace('\u0670','ا');w=STRIP.sub('',w)
    w=re.sub('[أإآٱ]','ا',w);w=re.sub('[ىیيے]','ي',w);w=re.sub('[ةۃہھ]','ه',w);w=w.replace('ک','ك').replace('ؤ','و').replace('ئ','ي').replace('ء','')
    w=re.sub('[^\u0621-\u064A]','',w).replace('ا','')
    return re.sub('وه$','ه',w)
GW=[];GA=[]   # global word list (normalized) and ayah index of every word
RAW=[]
for ai,t in enumerate(AYAT):
    for w in t.split():
        n=nw(w)
        if n:GW.append(n);GA.append(ai);RAW.append(w)
FIRST=collections.defaultdict(list)
for i,w in enumerate(GW):FIRST[w].append(i)
def key(n):
    """surah-name key: keeps the alifs (النساء ≠ الناس)"""
    n=re.sub('[\u064B-\u0653\u0670\u0640۔،.]','',n)
    n=re.sub('(?:سورۃ|سورة|سورہ|سورۂ|سُورَةُ)','',n).strip().replace(' ','')
    n=re.sub('^ال','',n)
    n=re.sub('[أإآٱ]','ا',n);n=re.sub('[ىیيے]','ي',n);n=re.sub('[ةۃہھ]','ه',n);n=n.replace('ک','ك').replace('ؤ','و').replace('ئ','ي').replace('ء','')
    return n
SIDX={key(x[1]):i+1 for i,x in enumerate(SUR)}
SIDX.update({key(k):v for k,v in {'ابراهیم':14,'ابراہیم':14,'بنی اسرائیل':17,'الاسراء':17,'المومنون':23,'المومن':40,'مومن':40,'غافر':40,'حم السجده':41,'حم سجدہ':41,'فصلت':41,'محمد':47,'الانعام':6,'الاعراف':7,'آل عمران':3,'ال عمران':3,'الفاتحه':1,'توبه':9,'توبة':9,'النور':24,'الدهر':76,'الانسان':76,'الاعلی':87,'الاعلیٰ':87}.items()})
def weak(w):return re.sub('[يوهة]','',re.sub('ت$','',w))
GL=''.join(GW);WST=[];WEN=[]          # letter stream of the whole Quran; start/end letter offsets of every word
_o=0
for w in GW:WST.append(_o);_o+=len(w);WEN.append(_o)
_ws=set(WST);_we=set(WEN)
GLW='';WSTW=[];WENW=[];_o=0       # same with the looser spelling key
for w in GW:
    x=weak(w);WSTW.append(_o);_o+=len(x);WENW.append(_o);GLW+=x
_wsw=set(WSTW);_wew=set(WENW)
import bisect
def _hits(stream,q,sset,eset,starts,ends):
    r=[];i=stream.find(q)
    while i>=0:
        e=i+len(q)
        if e in eset:
            if i in sset:r.append((bisect.bisect_left(starts,i),bisect.bisect_left(ends,e)+1))
            elif (i-1) in sset and stream[i-1] in 'وف':r.append((bisect.bisect_left(starts,i-1),bisect.bisect_left(ends,e)+1))   # the typist left out the و / ف written at the start of the word
        i=stream.find(q,i+1)
    return [(a,b-a) for a,b in r]
def find_words(ws):
    """(first word index, number of words) of every place where these letters occur in the Quran, on word boundaries.
    Second try with a looser spelling key (ي و ه ة ت dropped) for 10+ letters (typists vary: الحيوة / الحياة, بيدي / بيدَيَّ, رحمة / رحمت)"""
    q=''.join(ws)
    if len(q)<4:return []
    r=_hits(GL,q,_ws,_we,WST,WEN)
    if r:return r
    q2=''.join(weak(w) for w in ws)
    if len(q2)<10:return []
    return _hits(GLW,q2,_wsw,_wew,WSTW,WENW)
def render(p0,n):
    """Uthmani words p0..p0+n, ayah numbers between ayat (the site draws them as small circles)"""
    out=[];prev=GA[p0]
    for p in range(p0,p0+n):
        if GA[p]!=prev:out[-1]=out[-1]+' '+aind(AY2SA[prev][1]);prev=GA[p]
        out.append(RAW[p])
    return ' '.join(out)
def span_ref(p0,n):
    return AY2SA[GA[p0]],AY2SA[GA[p0+n-1]]
def resolve_name(nm):
    nm=re.sub(r'\s*(?:آیت|آیة|آیات|آیۃ)\s*$','',nm.strip())
    return SIDX.get(key(nm))
VRX=re.compile(r'﴿([^﴾]*)﴾')
def verse_core(s):
    s=s.strip();tail=''
    s=re.sub(r'[\s.…]*(?:الآية|الاية|الآیة|الآيه|الایة|الآیہ|الایہ|الآية)[\s.…]*$','',s) if False else s
    return s
def fix_verse(s,hint_surah=None):
    """returns (verse text, (a_surah,a_ayah,b_surah,b_ayah) or None)"""
    body=s.strip()
    body=re.sub(r'\s*(?:الآية|الاية|الآیة|الایة|الآيه|الآیہ)\s*$','',body)
    body=re.sub(r'\s*\d+\s*[؀۝]?\s*$','',body) if False else body
    segs=[x.strip() for x in re.split(r'\.{2,}|…|\s-\s*-\s*',body) if x.strip()]
    outs=[];locs=[]
    for sg in segs:
        ws=[x for x in (nw(w) for w in sg.split()) if x]
        pos=find_words(ws)
        if not pos:return None,None
        if len(pos)>1 and hint_surah:
            ph=[x for x in pos if AY2SA[GA[x[0]]][0]==hint_surah]
            if ph:pos=ph
        p0,n=pos[0]
        outs.append(render(p0,n));locs.append(span_ref(p0,n) if len(pos)==1 else None)
    loc=None
    if len(locs)==1:loc=locs[0]
    elif all(l for l in locs):loc=(locs[0][0][0],locs[0][0][1],locs[-1][1][0],locs[-1][1][1])
    if loc and len(loc)==2:loc=(loc[0][0],loc[0][1],loc[1][0],loc[1][1])
    return ' … '.join(outs),loc
def ref_str(loc):
    if not loc:return ''
    sa,aa,sb,ab=loc
    if sa==sb:return '['+SNAME[sa-1]+': '+(ud(aa) if aa==ab else ud(aa)+'-'+ud(ab))+']'
    return '['+SNAME[sa-1]+': '+ud(aa)+' - '+SNAME[sb-1]+': '+ud(ab)+']'
# a reference written in the text after the verse: [النور: ۵۳] (البقرة: ۲۵۶) [النور] (الاعراف) …
AFTER=re.compile(r'^\s*[\[(]\s*(?:(?:آخر|اول)\s+)?(?:سورۃ|سورہ|سورة|سورۂ)?\s*([^\s\[\]()\d:：،,]+(?:\s+(?!آیت|آیة|آیات)[^\s\[\]()\d:：،,]+)?(?:\s+(?:آیت|آیة|آیات|آیۃ))?)\s*(?:[:：،,]\s*(?:آیت|آیات|آیة)?\s*([\d۰-۹٠-٩]+(?:\s*[-–،]\s*[\d۰-۹٠-٩]+)?))?\s*[\])]')
BEFORE=re.compile(r'(?:سورۃ|سورہ|سورة|سورۂ)\s+([^\s:：\d()\[\]،,۔]+(?:\s+[^\s:：\d()\[\]،,۔]+)?)\s*[،,]?\s*(?:کی\s*)?(?:آیت|آیات)(?:\s*نمبر)?\s*[:：]?\s*\(?\s*([\d۰-۹٠-٩]+(?:\s*[-–،]\s*[\d۰-۹٠-٩]+)?)\s*\)?\s*(?:میں|کی)?\s*(?:ہے|ہیں)?\s*[:：]?\s*$')
def verses(text,lang):
    out=[];i=0
    for m in VRX.finditer(text):
        pre=text[i:m.start()];rest=text[m.end():]
        hint=None;cited=None
        # reference written BEFORE the verse («سورۃ النور، آیت: ۶۳ میں ہے:») – it becomes the usual [ref] after the verse
        bm=BEFORE.search(pre[-140:]) if lang=='ur' else None
        if bm:
            hint=resolve_name(bm.group(1))
            if hint:cited=(hint,toint(re.split(r'[-–،]',bm.group(2))[0]));pre=pre[:len(pre)-140+bm.start()] if len(pre)>140 else pre[:bm.start()];pre=pre.rstrip()+(' قرآن مجید میں ہے: ' if not pre.rstrip().endswith('کہ') else ' قرآن مجید میں ہے: ');ST['ref_before']+=1
        am=AFTER.match(rest)
        aref=None
        if am:
            si=resolve_name(am.group(1))
            if si:
                aref=(si,am.group(2));hint=hint or si
        v,loc=fix_verse(m.group(1),hint)
        if v is None:
            ST['verse_not_found']+=1
            ST.setdefault('nf',[]);
            out.append(pre+'﴿'+m.group(1)+'﴾');i=m.end();ST['nflist'] and None
            NF.append(m.group(1)[:80]);continue
        ST['verse_ok']+=1
        used=0
        if aref:
            used=am.end()
            if loc and loc[0]==aref[0]:r=ref_str(loc)
            elif loc and len(loc)==4:
                r=ref_str(loc);ST['ref_conflict']+=1;CONFL.append((SNAME[aref[0]-1],aref[1],r,v[:40]))
            elif aref[1]:
                nums=[toint(x) for x in re.findall(r'[\d۰-۹٠-٩]+',aref[1])]
                r='['+SNAME[aref[0]-1]+': '+('-'.join(ud(x) for x in nums))+']';ST['ref_mismatch']+=1
            else:r=ref_str(loc) if loc and loc[0]==aref[0] else '['+SNAME[aref[0]-1]+']'
        else:
            r=ref_str(loc)
            if cited and loc and loc[0]!=cited[0]:r='['+SNAME[cited[0]-1]+': '+ud(cited[1])+']';ST['ref_mismatch']+=1
        if r:ST['ref_set']+=1
        tr=''
        tm=re.match(r'^\s*\(([^()]{8,500})\)',text[m.end()+used:]) if lang=='ur' else None
        if tm:
            ws=[w for w in re.split(r'\s+',tm.group(1).strip()) if re.search('[ء-ي]',w)]
            nU=sum(1 for w in ws if bare(w) in STOPU or any(x in URDUSH for x in w))
            if len(ws)>=3 and nU>=2 and not any(wclass(w)=='S' for w in ws):
                tr=' ’’'+tm.group(1).strip()+'‘‘';used+=tm.end();ST['paren_translation']+=1
        out.append(pre+'﴿'+v+'﴾'+tr+(' '+r if r else ''))
        i=m.end()+used
    out.append(text[i:])
    return ''.join(out)
NF=[];CONFL=[]
# ---------------------------------------------------------------- Arabic inside Urdu text
URDUSH='ٹڈڑںےۓگچپژہۃکھیۂ'
HARK=re.compile('[\u064B-\u0652\u0670]')
ARONLY=re.compile('[يكةىأإٱه]')
def core(w):return re.sub(r'^[^؀-ۿ]+|[^؀-ۿ]+$','',w)
def bare(w):return STRIP.sub('',core(w))
STOPU=set(arlib.STOP)|set('اور یا تو کہ جو کیا ہے ہیں تھا تھی تھے کے کی کا کو میں سے نے پر ہو ہوا ہوئی نہ بھی اسی اس ان یہ وہ ہم تم آپ ایک دو تین چار پانچ بعد پہلے لیے لئے اگر لیکن مگر جب تب جس جن'.split())
def wclass(w):
    c=core(w)
    if not re.search('[ء-ي]',c):return 'N'
    b=bare(w)
    if b in STOPU:return 'U'
    h=len(HARK.findall(c))
    if any(x in URDUSH for x in c):
        # dagger alif (تعالیٰ) = Urdu spelling; vocalized word with a single stray Urdu letter (ی typed for ي) is still Arabic
        if h>=2 and not any(x in 'ٹڈڑںےۓگچپژہۃکھ' for x in c):return 'S'
        return 'U'
    hv=len(re.findall('[\u064B-\u0652\u0670]',c.replace('ً','')))
    if hv<2 and re.search('(?:ا|)لله$',b):return 'A'                       # «الله» / «بالله» alone says nothing
    if hv>=2 or (hv>=1 and ARONLY.search(c)) or ARONLY.search(c):return 'S'
    return 'A'
HON={'الله':'اللہ','رسول':'رسول','صلى':'صلی','عليه':'علیہ','وسلم':'وسلم','وآله':'وآلہ','رضي':'رضی','عنه':'عنہ','عنها':'عنہا','عنهم':'عنہم','عنهما':'عنہما','عليها':'علیہا','عليهم':'علیہم','عليهما':'علیہما','السلام':'السلام','رحمه':'رحمہ','رحمهم':'رحمہم','رحمها':'رحمہا','تعالى':'تعالیٰ','عز':'عز','وجل':'وجل','سبحانه':'سبحانہ','النبي':'نبی','النبى':'نبی','والسلام':'والسلام','والصلاة':'والصلاۃ','وبارك':'وبارک'}
def to_urdu_hon(run):
    ws=[bare(w) for w in run]
    if not ws:return None
    # only honorific/«رسول الله» words, nothing else
    if all(w in HON for w in ws) and any(w in ('صلى','رضي','رحمه','رحمهم','عنه','عنها','عنهم','عنهما','عليه','عليها','عليهم','عليهما','وسلم') for w in ws):
        return ' '.join(HON[w] for w in ws)
    return None
TOK=re.compile(r'(\s+)')
LEAD=re.compile(r'^[\(\[«"“”‘’\'*٭]+');TRAIL=re.compile(r'[\)\]»"“”‘’\'،؛:!؟?.۔…\-–—*٭]+$')
PH='\ue000';PHE='\ue001'
OPEN='([«"“‘'
CLOSEB=set(')]»')
CONNW=set(arlib.bare(w) for w in arlib.CONN)|set('وفي في من على عن إلى الى ان أن إن لا ما لم لن قال قالت ثم او أو و'.split())
def arabic_runs(text,lang='ur'):
    toks=TOK.split(text);idx=[i for i,t in enumerate(toks) if t and not t.isspace()]
    info={}
    for i in idx:
        t=toks[i];lead=LEAD.match(t);lead=lead.group(0) if lead else '';rest=t[len(lead):]
        tr=TRAIL.search(rest);tr=tr.group(0) if tr else '';c=rest[:len(rest)-len(tr)]
        info[i]=(lead,c,tr,wclass(c) if c and PH not in t else 'N')
    runs=[];cur=[]
    for i in idx:
        lead,c,tr,cl=info[i]
        if cl in('S','A'):
            if cur and any(ch in lead for ch in '([«'):runs.append(cur);cur=[]       # a new bracket opens: the old stretch ends
            cur.append(i)
            if '۔' in tr or any(ch in tr for ch in ')]»'):runs.append(cur);cur=[]      # sentence end / bracket closes
        else:
            if cur:runs.append(cur);cur=[]
    if cur:runs.append(cur)
    return toks,info,runs
PEEL=[('رضي','الله','عنه'),('رضي','الله','عنها'),('رضي','الله','عنهم'),('رضي','الله','عنهما'),('رضى','الله','عنه'),('رحمه','الله'),('رحمهم','الله'),('رحمها','الله'),('صلى','الله','عليه','وسلم'),('صلى','الله','عليه','وآله','وسلم'),('عليه','السلام'),('عليها','السلام'),('عليهم','السلام'),('عليهما','السلام')]
def peel(words):
    """trailing honorific words of a run -> (kept count, urdu honorific text)"""
    b=[bare(w) for w in words]
    for pat in sorted(PEEL,key=len,reverse=True):
        n=len(pat)
        if len(b)>=n and tuple(b[-n:])==pat:return len(b)-n,' '.join(HON.get(x,x) for x in pat)
    return len(words),''
def urduform(w):
    w=allah(w)
    w=re.sub('ي','ی',w);w=w.replace('ى','ی').replace('ك','ک').replace('ة','ۃ').replace('ه','ہ')
    return w
def allah(t):return re.sub(r'(?<![ء-ي])الله(?![ء-ي])','اللہ',t) if False else re.sub(r'(?:^|(?<=[^\u0621-\u064a]))الله(?=[^\u0621-\u064a]|$)','اللہ',t)
def balance(t):
    out=[];d=0
    for ch in t:
        if ch=='«':
            if d==0:out.append(ch)
            d+=1
        elif ch=='»':
            if d>0:
                d-=1
                if d==0:out.append(ch)
        else:out.append(ch)
    return ''.join(out)
def fix_arabic(text,lang='ur'):
    keep=[]
    def hold(m):keep.append(m.group(0));return PH+str(len(keep)-1)+PHE
    text=re.sub(r'﴿[^﴾]*﴾(?: \[[^\]]*\])?|\{[^{}]*\}',hold,text)
    isar=lambda ws:ws and not any(wclass(w)=='U' for w in ws) and any(wclass(w)=='S' for w in ws)
    text=balance(text)
    # existing «…»: Arabic stays Arabic, Urdu speech becomes ’’…‘‘
    def guil(m):
        c=m.group(1).replace('\u2060','');ws=[w for w in c.split() if re.search('[ء-ي]',w)]
        hh=to_urdu_hon(ws)
        if hh:ST['honorific']+=1;return hh
        return '«\u2060'+arlib.to_ar(c.strip())+'»' if isar(ws) else '’’'+c.strip()+'‘‘'
    text=re.sub(r'«([^»]*)»',guil,text)
    def quo(m):
        c=m.group(1).strip();ws=[w for w in c.split() if re.search('[ء-ي]',w)]
        return '«\u2060'+arlib.to_ar(c)+'»' if isar(ws) else '’’'+c+'‘‘'
    text=re.sub(r'[”“"]([^”“"\n]{1,400}?)[”“"]',quo,text)
    # a whole bracket [..] / (..) with only Arabic-script words and no Urdu word is Arabic (ی ک typed for ي ك are allowed here)
    def brk(m):
        c=m.group(2)
        if '«' in c or PH in c:return m.group(0)
        ws=[w for w in re.split(r'\s+',c.strip()) if re.search('[ء-ي]',w)]
        if len(ws)<2 or re.search('[0-9۰-۹٠-٩/]{2,}',c):return m.group(0)
        for w in ws:
            x=core(w)
            if bare(w) in STOPU or any(ch in 'ٹڈڑںےۓگچپژہۃھ' for ch in x):return m.group(0)
        if not any(wclass(w)=='S' or ARONLY.search(core(w)) for w in ws):return m.group(0)
        ST['bracket_arabic']+=1
        return '«\u2060'+arlib.to_ar(c.strip())+'»'
    text=re.sub(r'([\(\[])([^()\[\]«»]{4,400})([\)\]])',lambda m:(lambda r:r if r!=m.group(0) else m.group(0))(brk(m)),text)
    text=re.sub('«\u2060[^»]*»',hold,text)
    toks,info,runs=arabic_runs(text,lang)
    for run in runs:
        words=[info[i][1] for i in run];cls=[info[i][3] for i in run]
        first=info[run[0]];last=info[run[-1]]
        keepn,hon=peel(words)
        if hon:
            rest=run[:keepn]
            if not rest or not any(info[i][3]=='S' for i in rest):
                # name + honorific, or the honorific alone: all Urdu
                for k,i in enumerate(run):
                    l,c,t,cl=info[i]
                    if k<keepn:toks[i]=l+allah(c)+(t if k<keepn-1 else '')
                    else:toks[i]=''
                if keepn:toks[run[keepn-1]]=info[run[keepn-1]][0]+allah(info[run[keepn-1]][1])+' '+hon+last[2]
                else:toks[run[0]]=first[0]+hon+last[2]
                # swallow whitespace tokens inside the removed part
                for i in range(run[0]+1,run[-1]+1):
                    if toks[i].isspace() and i>run[max(keepn-1,0)]:toks[i]=''
                ST['honorific']+=1;continue
        lo,hi=0,len(run)
        core_run=run[lo:hi]
        if not core_run or not any(info[i][3]=='S' for i in core_run):
            for i in run:
                l,c,t,cl=info[i]
                if cl=='A':toks[i]=l+allah(c)+t
            continue
        # words trimmed at the edges stay Urdu text
        for i in run[:lo]+run[hi:]:
            l,c,t,cl=info[i];toks[i]=l+allah(c)+t
        if len(core_run)==1 and len(HARK.findall(info[core_run[0]][1]))<2:
            i=core_run[0];l,c,t,cl=info[i];toks[i]=l+urduform(c)+t
            for j in run:
                if j!=i:
                    l,c,t,cl=info[j];toks[j]=l+allah(c)+t
            ST['single_word_urdu']+=1;continue
        f=info[core_run[0]];e=info[core_run[-1]]
        lead=f[0] if lo==0 else '';tail=e[2] if hi==len(run) else ''
        paren=lead[-1:]=='(' and tail[:1]==')'
        parts=[]
        for k,i in enumerate(core_run):
            l,c,t,cl=info[i];parts.append((l if k>0 else '')+arlib.to_ar(c)+(t if k<len(core_run)-1 else ''))
        inner=' '.join(parts)
        if paren:lead=lead[:-1];tail=tail[1:];ST['paren_dropped']+=1
        toks[core_run[0]]=lead+'«\u2060'+inner+'»'+tail
        for i in range(core_run[0]+1,core_run[-1]+1):toks[i]=''
        if lo>0:toks[run[0]]=toks[run[0]]
        ST['arabic_run']+=1
    text=''.join(toks)
    text=re.sub(r'(?<![ء-ي«\u2060])\u2060','',text) if False else text
    # tidy: whitespace left by emptied tokens, book title + number
    text=re.sub(r'[ \t]{2,}',' ',text)
    text=re.sub(r'\(«\u2060([^»]+)»[:：]?\s+([۰-۹0-9/:،\- ]+)\)',lambda m:'«\u2060'+m.group(1)+'» ('+m.group(2).strip()+')',text)
    text=re.sub(r'\(\(([^()]*)\)\)',r'(\1)',text)
    text=re.sub(PH+r'(\d+)'+PHE,lambda m:keep[int(m.group(1))],text)
    return text
def fix_takhrij(text):
    """Haq's takhrij is scholars' Arabic: pure-Arabic text is marked with U+2060 at the start (the card then shows it whole in the Arabic font); mixed text gets the normal Arabic-in-Urdu treatment"""
    t=text.strip()
    if not t:return t
    ws=[w for w in t.split() if re.search('[ء-ي]',w)]
    nu=sum(1 for w in ws if bare(w) in STOPU and bare(w) not in ('کے',) )
    ur=sum(1 for w in ws if any(x in 'ٹڈڑںےۓگچپژہۃھ' for x in core(w)))
    if ws and nu<=1 and ur<=2:
        ST['takhrij_arabic']+=1
        return '\u2060'+arlib.to_ar(t)
    ST['takhrij_mixed']+=1
    return fix(t,'ur')
def fix(text,lang='ur'):
    if not text:return text
    text=text.replace('\r','')
    if '﴿' in text:text=verses(text,lang)
    if lang=='ur':text=balance(fix_arabic(text,lang))
    else:
        text=re.sub(r'[”“"]([^”“"\n]{1,400}?)[”“"]',lambda m:'«'+m.group(1).strip()+'»' if re.search('[\u064B-\u0652]',m.group(1)) else m.group(0),text)
    return text
