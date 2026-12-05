# 04-12-2026 owner: (1) "(10: 12)" -> "(10، 12)" in takhrij+tks; (2) 19 single-reference hadith get their reference red (both fields);
# (3) hadith 1-2242: red moved to the number that is red in the owner's Word file when that number stands in the short takhrij (tks).
# usage: takhrij_fix_comma_red.py [--write] <report.json> <word_red.json> <H4.json>
import re,json,sys,glob
write='--write' in sys.argv;a=[x for x in sys.argv[1:] if x!='--write'];rep,wordf,h4f=a
R0,R1='','';MK=re.compile('[-]')
W=json.load(open(wordf));H4={h['num']:h for h in json.load(open(h4f))}
def parse(s):
    out=[];red=False
    for ch in s:
        if ch==R0:red=True
        elif ch==R1:red=False
        elif ''<=ch<='':out.append((ch,None))   # other markers kept as zero-width tokens
        else:out.append((ch,red))
    return out
def build(p):
    o=[];red=False
    for ch,r in p:
        if r is None:o.append(ch);continue
        if r and not red:o.append(R0);red=True
        if not r and red:o.append(R1);red=False
        o.append(ch)
    if red:o.append(R1)
    return ''.join(o)
def plain(p):return ''.join(c for c,r in p if r is not None)
def idx(p):return [i for i,(c,r) in enumerate(p) if r is not None]
def brackets(p):
    ix=idx(p);t=''.join(p[i][0] for i in ix);res=[]
    for m in re.finditer(r'\(([^()]*)\)',t):res.append((ix[m.start()],ix[m.end()-1],m.group(1),[ix[k] for k in range(m.start()+1,m.end()-1)]))
    return res
def comma(p):
    ch=0
    for s,e,c,pos in brackets(p):
        if not re.fullmatch(r'[\d\s:،\-–/]+',c) or ':' not in c:continue
        # ':' -> '،' and make sure a space follows
        for k,i in enumerate(pos):
            if p[i][0]==':':
                p[i]=('،',p[i][1]);ch+=1
                nx=pos[k+1] if k+1<len(pos) else None
                if nx is not None and p[nx][0]!=' ':
                    p.insert(nx,(' ',False));return comma_again(p,ch)
    return p,ch
def comma_again(p,ch):
    p,c2=comma(p);return p,ch+c2
def nums(p):
    res=[]
    for s,e,c,pos in brackets(p):
        if not re.search(r'\d',c):continue
        for m in re.finditer(r'\d+',c):res.append((m.group(),[pos[k] for k in range(m.start(),m.end())]))
    return res
def setred(p,positions,v):
    for i in positions:p[i]=(p[i][0],v)
def unred_digits(p):
    for i,(c,r) in enumerate(p):
        if r and (c.isdigit() or c in '()'):p[i]=(c,False)
    return p
def reds_dig(p):return any(r and c.isdigit() for c,r in p)
L19=[366,411,412,438,441,481,501,695,775,842,945,1254,1329,1480,1743,1814,1961,1972,2083]
LAFZ={501:'3207',695:'2411',775:'24977',1329:'258',2083:'496,497'}
L19SET=set(L19)
files=sorted(glob.glob('data/d[0-9]*.js'),key=lambda x:int(re.findall(r'\d+',x)[0]))
rp={'comma':0,'l19':{},'word':{},'wordskip':{},'revert':[]}
def edit(n,field,s):
    p=parse(s)
    if build(p)!=s:return s
    p,c=comma(p);rp['comma']+=c
    if n in L19:
        want=LAFZ.get(n)
        ns=nums(p);cand=[x for x in ns]
        tg=None
        if want:
            tg=[x for x in ns if x[0] in want.split(',')]
        elif len(ns)>=1:
            tg=[ns[0]]
        if tg:
            unred_digits(p)
            for d,pos in tg:setred(p,pos,True)
            rp['l19'][n]=[d for d,_ in tg]
    elif n<=2242 and field=='tks':
        w=W.get(str(n))
        if w:
            wn=[re.sub(r'[()\s]','',x) for x in w['red'] if re.fullmatch(r'\(?\d+\)?',x.strip())]
            if wn:
                ns=nums(p);have=set(re.sub(r'\D','',x) for x in [build(parse(''))]) 
                found=[]
                for t in wn:
                    hit=[x for x in ns if x[0]==t]
                    if len(hit)==1:found.append(hit[0])
                    elif len(hit)>1:rp['wordskip'][n]='ambiguous '+t
                cur=[]
                if found and len(found)==len(set(f[0] for f in found)):
                    allrd=all(all(p[i][1] for i in pos) for d,pos in found)
                    onlyrd=sum(1 for c,r in p if r and c.isdigit())==sum(len(pos) for d,pos in found)
                    if not(allrd and onlyrd):
                        unred_digits(p)
                        for d,pos in found:setred(p,pos,True)
                        rp['word'][n]=[d for d,_ in found]
    return build(p)
for f in files:
    t=open(f,encoding='utf8').read();out=[];pos=0
    for m in re.finditer(r'\{"num":(\d+),',t):
        n=int(m.group(1));st=m.start();e=t.find('{"num":',m.end());e=len(t) if e<0 else e
        seg=t[st:e];new=seg
        for fld in('takhrij','tks'):
            tm=re.search(r'"%s":"((?:[^"\\]|\\.)*)"'%fld,new)
            if not tm:continue
            s=json.loads('"'+tm.group(1)+'"');s2=edit(n,fld,s)
            if s2!=s:new=new.replace(tm.group(0),'"%s":%s'%(fld,json.dumps(s2,ensure_ascii=False)),1)
        if new!=seg:out.append((st,e,new))
    if write and out:
        o=[];p=0
        for st,e,s2 in out:o.append(t[p:st]);o.append(s2);p=e
        o.append(t[p:]);open(f,'w',encoding='utf8').write(''.join(o))
json.dump(rp,open(rep,'w'),ensure_ascii=False,indent=1)
print('comma',rp['comma'],'l19',len(rp['l19']),'word',len(rp['word']),'skip',len(rp['wordskip']),'write' if write else 'dry')
