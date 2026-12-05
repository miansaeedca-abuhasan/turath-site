# Full Jami takhrij (field takhrij): the hadith's text MATCHES a cited book (TURATH_REFS lafz:true) but that reference's number could not be found
# as a number (the stored number is a volume/part or mis-parsed, or the book is written differently, e.g. أبوداود / أبو داود).
# Here the reference is found by the BOOK NAME in the takhrij itself: the number bracket that follows the author name (and the qualifier الكبير/الأوسط/الصغير).
# Only if exactly ONE such bracket exists. Nothing is touched if the takhrij already has a red number; 1-2242 and coloured ones untouched.
# usage: takhrij_red_label.py [--write] <report.json>
import re,json,sys,glob
write='--write' in sys.argv;rep=[a for a in sys.argv[1:] if a!='--write'][0]
S=open('data/meta.js',encoding='utf8').read();i=S.index('window.TURATH_REFS=')+19;d=0;k=i
while True:
    c=S[k]
    if c=='{':d+=1
    elif c=='}':
        d-=1
        if d==0:break
    k+=1
R=json.loads(S[i:k+1])
MK='[-]';RED=re.compile('([^]*)')
def nz(w):
    w=re.sub('[ً-ْٰـ]','',w);w=re.sub('[إأآٱ]','ا',w).replace('ى','ي').replace('ة','ه');return re.sub('[^ء-ي]','',w)
STOP={'في','المعجم','مسند','سنن','صحيح','كتاب','الامام','جامع','تفسيره','تفسير','سنه','المستدرك','علي','الصحيحين'}
QUAL={'الكبير','الاوسط','الصغير','الكبري'}
def keys(label):
    T=[nz(w) for w in label.split()];T=[w for w in T if w and w not in STOP]
    if not T:return None,set()
    q={w for w in T if w in QUAL};T=[w for w in T if w not in QUAL]
    if not T:return None,q
    a=T[0]+T[1] if T[0] in ('ابو','ابن','عبد') and len(T)>1 else T[0]
    return a,q
NUMB=re.compile(r'\(([^()]*\d[^()]*)\)')
def find(plain,label):
    a,q=keys(label)
    if not a:return []
    toks=[(m.group(),m.start(),m.end()) for m in re.finditer(r'\S+',plain)];N=[nz(t[0]) for t in toks]
    res=[]
    for i in range(len(toks)):
        w=N[i].lstrip('و') if N[i]!=a else N[i]
        ok=(w==a) or (N[i]==a) or (i+1<len(toks) and (N[i]+N[i+1]==a or w+N[i+1]==a))
        if not ok:continue
        j=i+1;gap=[]
        while j<len(toks) and j<i+10:
            m=NUMB.search(toks[j][0])
            if m and re.fullmatch(r'[\d\s/:ح،\-–,.]+',m.group(1)):
                if q and not (q&set(gap)):break
                res.append((toks[j][1]+m.start(),toks[j][1]+m.end(),m.group(1)));break
            gap.append(N[j]);j+=1
    return sorted(set(res))
files=sorted(glob.glob('data/d[0-9]*.js'),key=lambda x:int(re.findall(r'\d+',x)[0]))
done={};skip=[]
for f in files:
    t=open(f,encoding='utf8').read();ch=[]
    for m in re.finditer(r'\{"num":(\d+),',t):
        n=int(m.group(1));st=m.start();e=t.find('{"num":',m.end());e=len(t) if e<0 else e
        seg=t[st:e];tm=re.search(r'"takhrij":"((?:[^"\\]|\\.)*)"',seg)
        if not tm or n<=2242:continue
        tk=json.loads('"'+tm.group(1)+'"')
        if any(re.search(r'\d',x) for x in RED.findall(tk)) or re.search('[]',tk):continue
        lz=[x for x in R.get(str(n),[]) if x.get('lafz')]
        if len(lz)!=1:continue
        plain=re.sub(MK,'',tk);hs=find(plain,lz[0]['label'])
        if len(hs)!=1:skip.append((n,lz[0]['label'],len(hs)));continue
        a,b,txt=hs[0];j=0;pi=0
        while pi<a:
            if re.match(MK,tk[j]):j+=1;continue
            j+=1;pi+=1
        while re.match(MK,tk[j]):j+=1
        mm=re.fullmatch(r'\s*(\d+)\s*:\s*(\d+)\s*',txt)
        if mm:  # «(811: 259)» -> only the first number red (as in the existing marks)
            s0=j+1+(len(txt)-len(txt.lstrip()));L=len(mm.group(1));new=tk[:s0]+''+tk[s0:s0+L]+''+tk[s0+L:]
        else:
            L=b-a;new=tk[:j]+''+tk[j:j+L]+''+tk[j+L:]
        assert re.sub(MK,'',new)==plain
        ch.append((st,e,seg.replace(tm.group(0),'"takhrij":'+json.dumps(new,ensure_ascii=False),1)));done[n]=(lz[0]['label'],txt)
    if ch and write:
        out=[];p=0
        for st,e,s2 in ch:out.append(t[p:st]);out.append(s2);p=e
        out.append(t[p:]);open(f,'w',encoding='utf8').write(''.join(out))
json.dump({'done':done,'skip':skip},open(rep,'w'),ensure_ascii=False)
import collections;print('marked',len(done),'left',len(skip),'write' if write else 'dry',collections.Counter(x[2] for x in skip))
