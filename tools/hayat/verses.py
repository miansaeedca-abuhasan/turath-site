#!/usr/bin/env python3
"""Hayat as-Sahaba (Urdu `hayatussahabaur`): Quran verses typed inline become the site's verse style:
      ﴿vocalised Arabic﴾ [سورۃ: ۲۲۴]      (own paragraph)
      ’’translation‘‘                      (own paragraph)
Nothing is guessed: an Arabic run is taken only when, word by word, it is a contiguous piece of the site's own Quran text
(quran/ar_uthmani.js); the words are then written with the Quran's own letters (Arabic font).
A: «Arabic (سورت X آیت N)»  – the reference names the ayah, the run is searched inside it.
B: Arabic runs with no reference – found in the whole Quran; the reference is added only when the place is unique.
usage: python3 tools/hayat/verses.py [--dry] [--key hayatussahabaur]"""
import re,json,glob,sys,collections
DRY='--dry' in sys.argv
KEY=sys.argv[sys.argv.index('--key')+1] if '--key' in sys.argv else 'hayatussahabaur'
src=open('tools/tafsir_fix/verse_brackets.py',encoding='utf8').read()
g={};exec(compile(src[:src.index('RX=[')],'vb','exec'),g)
IDX=g['IDX'];sname=g['sname'];AYC=g['AYC'];UD=g['UD'];toint=g['toint'];lookup_key=g['key']
q=open('quran/ar_uthmani.js',encoding='utf8').read()
arr=json.loads(q[q.index('["ar_uthmani",')+len('["ar_uthmani",'):q.rindex(']')])
S=[];k=0
for c in AYC:S.append(arr[k:k+c]);k+=c
assert k==len(arr)
def nl(w):
    w=re.sub('[\u064B-\u065F\u0670\u0640\u06D6-\u06ED\u08D3-\u08FF]','',w)
    w=w.replace('ٱ','ا');w=re.sub('[أإآ]','ا',w)
    w=re.sub('[ةۃہھه]','ه',w);w=re.sub('[يیىےئ]','ي',w);w=w.replace('ک','ك').replace('ؤ','و').replace('ء','')
    return re.sub('[اويى]','',w) or w      # skeleton: long-vowel letters are written differently (الصلوة / الصلاة)
MARK=re.compile('^[\u06D6-\u06ED۞]+$')
# every ayah: raw words (without waqf marks) + normalised words
AW=[[ [w for w in a.split() if not MARK.match(w)] for a in s] for s in S]
AN=[[ [nl(w) for w in a] for a in s] for s in AW]
# phase B index: first 3 normalised words of every window inside one surah (across ayah borders)
SW=[];IX=collections.defaultdict(list)
for si,s in enumerate(AW):
    raw=[];nor=[];ay=[]
    for ai,a in enumerate(s):
        for w in a:raw.append(w);nor.append(nl(w));ay.append(ai+1)
    SW.append((raw,nor,ay))
    for i in range(len(nor)-2):IX[tuple(nor[i:i+3])].append((si,i))
ALIAS={'دھر':76,'معارج':70,'مؤمنون':23,'مومنون':23,'حشر':59,'طلاق':65,'زلزال':99,'نون':68,'ن':68,'حم سجدہ':41,'یٰسین':36,'یس':36,'محمد صلی اللہ علیہ وسلم':47,'بنی اسرائیل':17,'برات':9,'توبہ':9,'رحمن':55,'رحمان':55,'حجرات':49,'نساء':4,'آل عمران':3,'ال عمران':3}
def surah(nm):
    nm=nm.strip();i=IDX.get(lookup_key(nm))
    return i or ALIAS.get(nm)
REF=re.compile(r'[\(（]\s*(?:قرآن\s*)?(?:کی\s*)?(?:سورت|سورۃ|سورہ|سورة)\s+([^\d۰-۹٠-٩()،,:]+?)\s*[،,]?\s*(?:کی\s*)?آ[یي]ت(?:\s*نمبر)?\s*[:：]?\s*([\d۰-۹٠-٩]+)(?:\s*[-–،,]\s*([\d۰-۹٠-٩]+))?([^()]{0,60})[\)）]')
st=collections.Counter()
STRIP='()«»﴿﴾[]،۔:؛"“”‘’.!؟'
def ref_str(si,a,b):
    return ' ['+sname(si)+': '+str(a).translate(UD)+('-'+str(b).translate(UD) if b and b!=a else '')+']'
def toks_before(t,pos):
    h=t[:pos];m=re.search(r'[\(«（\s]*$',h);end=len(h)-len(m.group(0));h2=h[:end]
    toks=[(x.start(),x.end(),x.group()) for x in re.finditer(r'\S+',h2)]
    out=[]
    for s,e,w in reversed(toks):
        if out and '\n' in t[e:out[-1][0]]:break
        out.append((s,e,w))
        if len(out)>80:break
    out.reverse();return out,end
def refA(t):
    res=[];last=0
    for m in REF.finditer(t):
        nm,a,b,tail=m.group(1).strip(),toint(m.group(2)),m.group(3),m.group(4)
        si=surah(nm)
        if not si:st['noname']+=1;continue
        a2=toint(b) if b else a
        if not(1<=a<=a2<=AYC[si-1]):st['badref']+=1;continue
        raw=[];nor=[]
        for x in range(a,a2+1):raw+=AW[si-1][x-1];nor+=AN[si-1][x-1]
        cand,end=toks_before(t,m.start());found=None
        for s0 in range(len(cand)):
            seg=cand[s0:]
            if seg[0][0]<last:continue
            tk=[nl(w.strip(STRIP)) for _,_,w in seg]
            if any(not x for x in tk) or len(tk)>len(nor):continue
            for i in range(len(nor)-len(tk)+1):
                if nor[i:i+len(tk)]==tk:found=(seg[0][0],i,i+len(tk));break
            if found:break
        if not found:st['norun']+=1;continue
        s_,i0,i1=found
        if i1-i0<2:st['short']+=1;continue
        pre=t[:s_];pre=re.sub(r'[\(«（]\s*$','',pre);s_=len(pre)
        verse=' '.join(raw[i0:i1])
        rep='\n﴿'+verse+'﴾'+ref_str(si,a,a2 if b else None)+(' ('+tail.strip()+')' if tail.strip() else '')+'\n'
        res.append((s_,m.end(),rep));last=m.end();st['A']+=1
    return res
def refB(t,skip):
    """Arabic runs of vocalised words that are a piece of the Quran (no reference written)."""
    res=[];HAR=re.compile('[\u064B-\u0652\u0670]')
    toks=[(x.start(),x.end(),x.group()) for x in re.finditer(r'\S+',t)]
    i=0;n=len(toks)
    def inskip(p):return any(a<=p<b for a,b in skip)
    while i<n:
        s,e,w=toks[i]
        if inskip(s) or not HAR.search(w):i+=1;continue
        j=i
        while j+1<n and (HAR.search(toks[j+1][2]) or MARK.match(toks[j+1][2].strip(STRIP))) and not inskip(toks[j+1][0]):j+=1
        run=[x for x in toks[i:j+1]]
        # trim brackets/punctuation tokens and waqf marks at the ends
        words=[(a,b,w.strip(STRIP)) for a,b,w in run]
        words=[x for x in words if x[2] and not MARK.match(x[2])]
        i=j+1
        if len(words)<4:continue
        nor=[nl(x[2]) for x in words];L=len(nor);hit=None
        for a0 in range(0,L-3):                       # longest window first
            for b0 in range(L,a0+3,-1):
                tk=nor[a0:b0];ps=IX.get(tuple(tk[:3]),[]);ok=[]
                for si,p in ps:
                    if SW[si][1][p:p+len(tk)]==tk:ok.append((si,p))
                if ok:hit=(a0,b0,ok);break
            if hit:break
        if not hit:continue
        a0,b0,ok=hit
        if b0-a0<4:continue
        si,p=ok[0];raw,nn,ay=SW[si]
        verse=' '.join(raw[p:p+(b0-a0)])
        unique=len(ok)==1
        a1,a2=ay[p],ay[p+(b0-a0)-1]
        whole=(p==0 or ay[p-1]!=a1) and (p+b0-a0>=len(ay) or ay[p+b0-a0]!=a2)
        ref=ref_str(si+1,a1,a2) if unique else ''
        s_=words[a0][0];e_=words[b0-1][1]
        pre=t[:s_];post=t[e_:]
        wrapped=re.search(r'[\(«（]\s*$',pre) and re.match(r'\s*[\)»）]',post)
        if wrapped:
            pre=re.sub(r'[\(«（]\s*$','',pre);s_=len(pre);m2=re.match(r'\s*[\)»）]',post);e_+=m2.end()
        # an existing reference right after ( … ) is left to phase A
        res.append((s_,e_,'\n﴿'+verse+'﴾'+ref+'\n'));st['B']+=1
        if not unique:st['Bnoref']+=1
    return res
def splice(t,reps):
    reps=sorted(reps,key=lambda x:x[0]);out=[];pos=0
    for s,e,r in reps:
        if s<pos:continue
        out.append(t[pos:s]);out.append(r);pos=e
    out.append(t[pos:]);return ''.join(out)
TR=re.compile(r'(\n)[ \t]*ترجمہ\s*[:：]?\s*(’’[^\n]*?‘‘)')
TR2=re.compile(r'(\n)[ \t]*ترجمہ\s*[:：]?[ \t]*([^\n’‘]{4,}?)[ \t]*(?=\n)')
def fix(t):
    if '﴿' in t and False:pass
    skip=[(m.start(),m.end()) for m in re.finditer(r'﴿[^﴾]*﴾',t)]
    A=refA(t);t2=splice(t,A)
    skip=[(m.start(),m.end()) for m in re.finditer(r'﴿[^﴾]*﴾',t2)]
    B=refB(t2,skip);t3=splice(t2,B)
    t3=re.sub(r'\n[ \t]*\n+','\n',t3)
    # translation paragraph right after a verse
    def tr(m):return m.group(1)+m.group(2)
    t3=re.sub(r'(\]|﴾)\n[ \t]*ترجمہ\s*[:：]?\s*(’’)',r'\1\n\2',t3)
    t3=re.sub(r'(\]|﴾)[ \t]+ترجمہ\s*[:：]?\s*(’’)',r'\1\n\2',t3)
    return t3
def sections():
    for f in sorted(glob.glob('coll/%s_ur_*.js'%KEY)):
        s=open(f,encoding='utf8').read();a=s.index(',[[')+1;b=s.rindex(')')
        yield f,s[:a],json.loads(s[a:b]),s[b:]
if __name__=='__main__':
    tot=0;ex=[]
    for f,h,rows,tail in sections():
        ch=0
        for r in rows:
            n=fix(r[1])
            if n!=r[1]:
                ch+=1
                if len(ex)<6 and '﴿' in n:i=n.index('﴿');ex.append(n[max(0,i-120):i+330])
                r[1]=n
        tot+=ch
        if ch and not DRY:open(f,'w',encoding='utf8').write(h+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+tail)
    print('rows changed',tot,dict(st))
    for e in ex:print(repr(e));print()
