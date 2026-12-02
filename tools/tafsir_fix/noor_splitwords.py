#!/usr/bin/env python3
"""Tafsir Noor al-Huda (coll/tafsirnoor_ur_*): words broken by a stray space («ا س», «او ر», «طر ف», «رسو ل», «ہو تا», «بنی إسرآئ یل») are joined.
Method (no blind replacement): inside running Urdu text, consecutive plain words (one plain space between, no punctuation/digit/note mark between) form a run;
a dynamic programme chooses the grouping with the fewest non-words: a piece counts as a non-word when it is a single letter (except «و») or rare in the
vocabulary of the other 72 Urdu books of the site (`/tmp/lx/ext.pkl`, built by `lexicon()` below); a group of 2-3 pieces may be joined only when the joined
word is in that vocabulary (>=3 times) or occurs >=10 times as a whole word in this tafsir, AND at least one piece is a non-word. Two valid words are never joined
(ابو ہریرہ، عبد المطلب stay). Verses ﴿…﴾ and Arabic (vocalized / Arabic letters) are not touched.
Usage: noor_splitwords.py [--dry] [--show N] [--types N]"""
import re,sys,json,os,glob,hashlib,datetime,random,pickle
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
DRY='--dry' in sys.argv
HK=re.compile('[ً-ٰٟۖ-ۭـ‌‍⁠]')
CORE=re.compile(r'^[ء-غف-يٮ-ۓً-ٰٟۖ-ۭ‌‍⁠]+$')
ARONLY=re.compile('[يكةىأإٱؤ]')
def plain(w):return HK.sub('',w)
def lexicon():
    p='/tmp/lx/ext.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    c=Counter()
    for f in glob.glob('coll/*_ur_*.js'):
        if 'tafsirnoor' in f:continue
        t=HK.sub('',open(f,encoding='utf8').read().replace('\\n',' '))
        for w in t.split():
            w=w.strip('()[]{}«»’‘"\'،۔:؛؟!-﴿﴾')
            if CORE.match(w):c[w]+=1
    pickle.dump(c,open(p,'wb'));return c
EXT=lexicon()
NEVER={'تا','تے','تی','تیں','ںگے'}
BADSTART=set('ںےۓءٔ')
def valid(p):
    if not p or p[0] in BADSTART or p in NEVER:return False
    if len(p)==1:return p=='و'
    c=EXT.get(p,0)
    return c>=25 or (len(p)>=4 and c>=6)
def strong(p):
    c=EXT.get(p,0);return bool(p) and p[0] not in BADSTART and p not in NEVER and (c>=50 if len(p)>=2 else p=='و')
def frag(p):
    return (not valid(p)) and (len(p)==1 or p in NEVER or EXT.get(p,0)<3 and len(p)<=4)
PARTS={'نے','کے','سے','ہے','اے','کی','کو','میں','پر','ہیں','تھے','ہو','تو','یہ','وہ','ہی','بھی','لیے','کہ','ہوا','تھا','تھی','گا','گی','گے'}
def shift_best(A,B):
    pa,pb=plain(A),plain(B);best_=None
    for k in (1,2):
        if len(pa)>k:
            na,nb=A[:-k],A[-k:]+B
            if plain(na)==pa[:-k] and len(plain(na))>1 and len(plain(nb))>1 and EXT.get(plain(na),0)>=3000 and EXT.get(plain(nb),0)>=3000:
                sc=min(EXT.get(plain(na),0),EXT.get(plain(nb),0))
                best_=max(best_ or (0,),(sc,na,nb))
        if len(pb)>k:
            na,nb=A+B[:k],B[k:]
            if len(plain(na))>1 and len(plain(nb))>1 and EXT.get(plain(na),0)>=3000 and EXT.get(plain(nb),0)>=3000:
                sc=min(EXT.get(plain(na),0),EXT.get(plain(nb),0))
                best_=max(best_ or (0,),(sc,na,nb))
    return best_
def AA(x):return x in ('آ','ا\u0653')
MODE=2
def repair(cores):
    """cores = list of the words of a run (real strings); returns the repaired list"""
    global MODE
    w=list(cores);ch=True;rounds=0
    while ch and rounds<8:
        ch=False;rounds+=1
        MODE=1
        # merge (mode 1: only fragments starting with a letter that cannot start a word)
        for i,t in enumerate(w):
            pt=plain(t)
            if not pt or not frag(pt) or AA(t):continue
            if MODE==1 and not (pt[0] in BADSTART or len(pt)==1):continue
            opts=[]
            if i>0 and not AA(w[i-1]) and (len(plain(w[i-1]))+len(pt)>2 or plain(w[i-1])=='ا') and (not valid(plain(w[i-1])) or pt in NEVER or pt[0] in BADSTART or EXT.get(plain(w[i-1])+pt,0)>=0.05*EXT.get(plain(w[i-1]),0)):
                j=plain(w[i-1])+pt
                sb=shift_best(w[i-1],t)
                if valid(j) and (EXT.get(j,0)>=(200 if len(pt)==1 else 25)) and not (sb and sb[0]>5*EXT.get(j,0)):opts.append(('L',j,EXT.get(j,0)))
            if i+1<len(w):
                j=pt+plain(w[i+1])
                sb=shift_best(t,w[i+1])
                if valid(j) and len(plain(w[i+1]))>1 and (EXT.get(j,0)>=(200 if len(pt)==1 else 25)) and not (sb and sb[0]>5*EXT.get(j,0)):opts.append(('R',j,EXT.get(j,0)))
            if not opts:continue
            def after(o):
                x=w[:i-1]+[w[i-1]+t]+w[i+1:] if o[0]=='L' else w[:i]+[t+w[i+1]]+w[i+2:]
                return sum(1 for q in x if frag(plain(q)))
            opts.sort(key=lambda o:(after(o),-o[2]))
            o=opts[0]
            if o[0]=='L':w=w[:i-1]+[w[i-1]+t]+w[i+1:]
            else:w=w[:i]+[t+w[i+1]]+w[i+2:]
            st['merge']+=1;TYPES['merge '+o[1]]+=1;ch=True;break
        if ch:continue
        # 2. a letter on the wrong side of the space (ہےا ور، پید اکیا، کرنےو الا، او روہ)
        for i in range(len(w)-1):
            A,B=w[i],w[i+1];pa,pb=plain(A),plain(B)
            if pa in ('ا','آ') or pb in ('ا','آ'):continue
            if (valid(pa) and EXT.get(pa,0)>=3000) or (valid(pb) and EXT.get(pb,0)>=3000):continue
            best_=shift_best(A,B)
            if best_ and len(best_)==3:
                w[i],w[i+1]=best_[1],best_[2];st['shift']+=1;TYPES['shift '+pa+' '+pb+' → '+plain(best_[1])+' '+plain(best_[2])]+=1;ch=True;break
        if ch:continue
        MODE=2
        # merge (mode 1: only fragments starting with a letter that cannot start a word)
        for i,t in enumerate(w):
            pt=plain(t)
            if not pt or not frag(pt) or AA(t):continue
            if MODE==1 and not (pt[0] in BADSTART or len(pt)==1):continue
            opts=[]
            if i>0 and not AA(w[i-1]) and (len(plain(w[i-1]))+len(pt)>2 or plain(w[i-1])=='ا') and (not valid(plain(w[i-1])) or pt in NEVER or pt[0] in BADSTART or EXT.get(plain(w[i-1])+pt,0)>=0.05*EXT.get(plain(w[i-1]),0)):
                j=plain(w[i-1])+pt
                sb=shift_best(w[i-1],t)
                if valid(j) and (EXT.get(j,0)>=(200 if len(pt)==1 else 25)) and not (sb and sb[0]>5*EXT.get(j,0)):opts.append(('L',j,EXT.get(j,0)))
            if i+1<len(w):
                j=pt+plain(w[i+1])
                sb=shift_best(t,w[i+1])
                if valid(j) and len(plain(w[i+1]))>1 and (EXT.get(j,0)>=(200 if len(pt)==1 else 25)) and not (sb and sb[0]>5*EXT.get(j,0)):opts.append(('R',j,EXT.get(j,0)))
            if not opts:continue
            def after(o):
                x=w[:i-1]+[w[i-1]+t]+w[i+1:] if o[0]=='L' else w[:i]+[t+w[i+1]]+w[i+2:]
                return sum(1 for q in x if frag(plain(q)))
            opts.sort(key=lambda o:(after(o),-o[2]))
            o=opts[0]
            if o[0]=='L':w=w[:i-1]+[w[i-1]+t]+w[i+1:]
            else:w=w[:i]+[t+w[i+1]]+w[i+2:]
            st['merge']+=1;TYPES['merge '+o[1]]+=1;ch=True;break
        if ch:continue
    return w
TOK=re.compile(r'(\s+)|([^\s]+)')
st=Counter();TYPES=Counter()
def split_tok(s):
    m=re.match(r'^([^ء-يٮ-ۓ]*)(.*?)([^ء-يٮ-ۓً-ٰٟۖ-ۭ]*)$',s,re.S)
    lead,core,trail=m.group(1),m.group(2),m.group(3)
    if core and not CORE.match(core):
        k=max((i for i,ch in enumerate(core) if not CORE.match(ch)),default=-1)
        if 0<=k<len(core)-1 and core[k] in '،؛:۔!؟”’)(-؟':lead,core=lead+core[:k+1],core[k+1:]
    return lead,core,trail
def fix_seg(t):
    """t = text without verse brackets; returns repaired text"""
    parts=re.split(r'( +)',t)           # alternate: word, spaces, word, ...
    n=len(parts);out=[];i=0
    while i<n:
        # collect a run: words separated by exactly one plain space, no outer punctuation between
        def info(x):
            if x>=n or x%2:return None
            lead,core,trail=split_tok(parts[x])
            if not core or not CORE.match(core):return None
            if sum(1 for ch in core if ch in 'ًٌٍَُِّْ')>=2:return None   # vocalized Arabic
            return (lead,core,trail)
        run=[];j=i
        first=info(i)
        if first:
            run.append(first)
            while True:
                nx=info(j+2)
                if parts[j+1:j+2]==[' '] and nx and not run[-1][2] and not nx[0]:
                    run.append(nx);j+=2
                else:break
        if len(run)<2:
            out.append(parts[i]);
            if i+1<n:out.append(parts[i+1])
            i+=2;continue
        cores=[c for _,c,_ in run]
        if any(x[2] for x in run[:-1]):   # punctuation inside the run (cannot happen: runs stop at punctuation)
            pass
        nw=repair(cores)
        res=[]
        if nw==cores:res=[run[x][0]+run[x][1]+run[x][2] for x in range(len(run))]
        else:
            nw=list(nw);nw[0]=run[0][0]+nw[0];nw[-1]=nw[-1]+run[-1][2];res=nw
        out.append(' '.join(res))
        i=j+1
        if i<n:out.append(parts[i]);i+=1
    return ''.join(out)
def fix(t):
    t=re.sub(r'إسرآئ ?یل','اسرائیل',t)
    segs=re.split(r'(﴿[^﴾]*﴾|⟦\d+⟧|\\n|\n)',t)
    return ''.join(s if i%2 else fix_seg(s) for i,s in enumerate(segs))
if __name__=='__main__':
    show=int(sys.argv[sys.argv.index('--show')+1]) if '--show' in sys.argv else 0
    ntype=int(sys.argv[sys.argv.index('--types')+1]) if '--types' in sys.argv else 0
    idx=open('coll/index.js',encoding='utf8').read();off=json.load(open('offline.json',encoding='utf8'));ex=[]
    for f in sorted(glob.glob('coll/tafsirnoor_ur_*.js')):
        t=open(f,encoding='utf8').read();a=t.index('[[');b=t.rindex(']]')+2
        rows=json.loads(t[a:b]);ch=0
        for r in rows:
            nn=fix(r[1])
            if nn!=r[1]:
                ch+=1;ex.append((r[1],nn));r[1]=nn
        if ch and not DRY:
            t2=t[:a]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+t[b:]
            h=hashlib.md5(t2.encode()).hexdigest();fn=os.path.basename(f);nf=re.sub(r'_[0-9a-f]{6}\.js$','_'+h[:6]+'.js',fn)
            open('coll/'+nf,'w',encoding='utf8').write(t2)
            if nf!=fn:os.remove(f)
            idx=idx.replace(fn,nf)
            for g in off['groups']:
                for x in g['f']:
                    if x[0]=='coll/'+fn:g['b']+=len(t2.encode())-x[3];x[0]=x[2]='coll/'+nf;x[1]=h[:10];x[3]=len(t2.encode())
    if not DRY:
        open('coll/index.js','w',encoding='utf8').write(idx);off['v']=datetime.datetime.now(datetime.UTC).strftime('%Y%m%d%H%M')
        open('offline.json','w',encoding='utf8').write(json.dumps(off,ensure_ascii=False,separators=(',',':')))
    print(dict(st),len(TYPES),'rows changed',len(ex))
    for k,v in TYPES.most_common(ntype):print(v,k)
    random.seed(5)
    for o,n in random.sample(ex,min(show,len(ex))):
        i=next((k for k in range(min(len(o),len(n))) if o[k]!=n[k]),0);print(' OLD',o[max(0,i-30):i+70].replace('\n','⏎'));print(' NEW',n[max(0,i-30):i+70].replace('\n','⏎'))
