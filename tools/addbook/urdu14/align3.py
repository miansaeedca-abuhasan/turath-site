import json,re,sys,os
os.chdir('/home/claude/turath-site')
key,srcf=sys.argv[1],sys.argv[2]
s=open('coll/index.js',encoding='utf8').read();A=json.loads(s[s.index('(')+1:s.rindex(')')]);e=[x for x in A if x['key']==key][0]
R={}
for a,b,f in e['files']['ar']:
    t=open('coll/'+f,encoding='utf8').read()
    for r in json.loads(t[t.index('[['):t.rindex(']]')+2]):R[r[0]]=r
ids=sorted(R)
_an=(e.get('an') or {}).get('_r') or []
def printed(i):
    for a,p,c in _an:
        if a<=i<a+c:return p+(i-a)
    return i if (not _an or i<_an[0][0]) else None
MAP={ord(x):y for x,y in zip('أإآىةؤئکیہۃ','ااايهويكيهه')}
def toks(t):
    t=re.sub('[\u064b-\u065f\u0670\u06d6-\u06ed\u0640]','',t).translate(MAP)
    return re.findall(r'[\u0621-\u064a]+',t)
d=json.load(open(srcf));E_=d['entries'] if isinstance(d,dict) else d
etok=[toks(x['arabic']) for x in E_];rtok={i:toks(R[i][1]) for i in ids}
N=30
def sim(a,b):
    a=a[:N];b=b[:N]
    if len(a)<2 or len(b)<2:return 0
    sa=set(zip(a,a[1:]));sb=set(zip(b,b[1:]))
    return len(sa&sb)/max(1,min(len(sa),len(sb)))
def find4(rt,et):
    if len(rt)<4:return -1
    k=tuple(rt[:4])
    for p in range(len(et)-3):
        if tuple(et[p:p+4])==k:return p
    return -1
N2=80
def bg(t):
    t=t[:N2];return set(zip(t,t[1:]))
rb={i:bg(rtok[i]) for i in ids};eb=[bg(t) for t in etok]
def sim2(i,j):
    x=rb[i];y=eb[j]
    if len(x)<2 or len(y)<2:return 0
    return len(x&y)/max(1,min(len(x),len(y)))
import bisect
# anchors: row -> best entry in a wide window from greedy pointer, only strong & unique
rowent={};miss=[]
p=0;anch=[];fails=0
for i in ids:
    best=(0,-1);second=0
    for j in range(max(0,p-2),min(len(E_),p+10+min(300,8*fails if anch else 80))):
        sc=sim2(i,j)
        if sc>best[0]:second=best[0];best=(sc,j)
        elif sc>second:second=sc
    if best[0]>=0.8 and best[0]-second>=0.15:anch.append((i,best[1]));p=best[1]+1;fails=0
    else:fails+=1
# LIS on entries (strictly increasing)
tails=[];idx=[];prev=[-1]*len(anch)
for n,(i,j) in enumerate(anch):
    k=bisect.bisect_left(tails,j)
    if k==len(tails):tails.append(j);idx.append(n)
    else:tails[k]=j;idx[k]=n
    prev[n]=idx[k-1] if k else -1
ch=[];n=idx[-1] if idx else -1
while n>=0:ch.append(anch[n]);n=prev[n]
ch.reverse()
for i,j in ch:rowent[i]=(j,0)
bounds=[(0,-1)]+ch+[(ids[-1]+1,len(E_))]
pos={i:k for k,i in enumerate(ids)}
for (i0,j0),(i1,j1) in zip(bounds,bounds[1:]):
    rs=[i for i in ids if i0<i<i1];es=list(range(j0+1,j1))
    if not rs:continue
    if len(rs)*len(es)>4e6:miss+=rs;continue
    R_,E2=len(rs),len(es)
    # DP: maximise sum(sim-0.25) over monotone matches (several rows may not share an entry here)
    NEG=-1e9;M=[[0.0]*(E2+1) for _ in range(R_+1)];T=[[0]*(E2+1) for _ in range(R_+1)]
    for a in range(1,R_+1):
        for b in range(1,E2+1):
            sc=sim2(rs[a-1],es[b-1]);best=M[a-1][b];t=1
            if M[a][b-1]>best:best=M[a][b-1];t=2
            if sc>=0.25 and M[a-1][b-1]+sc-0.2>best:best=M[a-1][b-1]+sc-0.2;t=3
            M[a][b]=best;T[a][b]=t
    a,b=R_,E2
    while a>0 and b>0:
        t=T[a][b]
        if t==3:rowent[rs[a-1]]=(es[b-1],0);a-=1;b-=1
        elif t==1:a-=1
        else:b-=1
for i in ids:
    if i not in rowent:miss.append(i)
# rows still unmatched: continuation inside an entry already used by the previous matched row
srt=sorted(rowent)
for i in list(miss):
    k=bisect.bisect_left(srt,i)
    if k==0:continue
    j,_=rowent[srt[k-1]];q=find4(rtok[i],etok[j])
    if q>0:rowent[i]=(j,q);miss.remove(i)

usedE0={v[0] for v in rowent.values()}
srt2=sorted(rowent)
for i in list(miss):
    k=bisect.bisect_left(srt2,i)
    lo=rowent[srt2[k-1]][0] if k>0 else 0;hi=rowent[srt2[k]][0] if k<len(srt2) else len(E_)-1
    best=(0,-1)
    for j in range(lo+1,hi):
        if j in usedE0:continue
        sc=sim2(i,j)
        if sc>best[0]:best=(sc,j)
    if best[0]>=0.12:rowent[i]=(best[1],0);usedE0.add(best[1]);miss.remove(i);srt2=sorted(rowent)

# a missing row directly BEFORE a matched row whose entry contains both rows
for i in sorted(miss):
    if i not in miss or i+1 not in rowent or rowent[i+1][1]!=0:continue
    j=rowent[i+1][0]
    if any(v[0]==j and k!=i+1 for k,v in rowent.items()) :continue
    q=find4(rtok[i],etok[j])
    if q<0:continue
    q2=find4(rtok[i+1],etok[j])
    if q2<=q:q2=q+max(1,len(rtok[i]))
    rowent[i]=(j,q if q>0 else 0);rowent[i+1]=(j,q2);miss.remove(i)

# unmatched rows that follow a matched row with no unused entry in between: continuation of that entry (split by Arabic length)
srt3=sorted(rowent);cont=0
i_=0
msset=set(miss)
for r0 in srt3:
    if rowent[r0][1]!=0:continue
    run=[];x=r0+1
    while x in msset and x in rtok:run.append(x);x+=1
    if not run:continue
    j=rowent[r0][0]
    nxt=[v[0] for k2,v in rowent.items() if k2>run[-1]]
    if nxt and min(nxt)<=j:continue
    grp=[r0]+run;tot=sum(len(rtok[g]) for g in grp);L=len(etok[j])
    if tot==0 or not (0.5<=L/tot<=2.2):continue
    acc=len(rtok[r0])
    for g in run:
        rowent[g]=(j,int(acc*L/tot));acc+=len(rtok[g]);miss.remove(g);cont+=1
print('continuation rows',cont)

usedE={v[0] for v in rowent.values()}
ent2row={}
for i,(j,q) in rowent.items():
    if q==0:ent2row.setdefault(j,i)
mrows={}
srtE=sorted(ent2row)
for j in range(len(E_)):
    if j in usedE or len(etok[j])<4:continue
    k=bisect.bisect_left(srtE,j)
    r0=ent2row[srtE[k-1]] if k>0 else ids[0]
    r1=ent2row[srtE[k]] if k<len(srtE) else ids[-1]
    tk=tuple(etok[j][:4]);hit=None
    for i in ids:
        if i<r0:continue
        if i>r1:break
        rt=rtok[i]
        for p in range(len(rt)-3):
            if tuple(rt[p:p+4])==tk:hit=(i,p);break
        if hit:break
    if hit:mrows.setdefault(hit[0],[]).append((hit[1],j))
print('entries attached inside rows',sum(len(v) for v in mrows.values()))
# group
byent={}
for i,(j,q) in rowent.items():byent.setdefault(j,[]).append((q,i))
D=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789 '.replace(' ','9')[:10]) if False else None
def num(t):return int(t.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹','01234567890123456789')))
mk=re.compile(r'(?<![\d۰-۹٠-٩])([۰-۹0-9٠-٩]{1,5})\s*[-–۔]\s+')
mk2=re.compile(r'(?<![\d۰-۹٠-٩])[\d۰-۹٠-٩]{1,5}\s*[-–۔]\s+')
def strip_head(x):
    u=x['urdu'].strip();u=re.sub(r'\s*\[[\d۰-۹٠-٩]+/[\d۰-۹٠-٩]+\]\s*',' ',u).strip()
    BAD=('خبر دی','ہم سے','ہمیں ','مجھ سے','مجھے ','حدیث بیان','نے کہا','کہا:','بیان کیا','بیان کی،')
    for m in mk.finditer(u[:600]):
        h=u[:m.start()].strip()
        if '۔' in m.group(0) and h and (len(h)>200 or any(b in h for b in BAD)):continue
        if h and (len(h)>420 or any(b in h for b in BAD)):return '',u
        return h,u[m.end():].strip()
    return '',u
out={};prevh='';st={'single':0,'split':0,'marker':0,'sentence':0,'lost':0};heads=0
for j in sorted(byent):
    h,u=strip_head(E_[j]);lst=sorted(byent[j])
    hn=re.sub(r'\s+','',h)
    htxt=''
    if h and hn!=prevh and len(h)<400:htxt='§'+h+'\n';heads+=1
    if h:prevh=hn
    if len(lst)==1:out[lst[0][1]]=htxt+u;st['single']+=1;continue
    L=max(1,len(etok[j]));cuts=[];ms=[m.start() for m in mk2.finditer(u) if m.start()>8];ok=True;kind='marker';used=set()
    mm=[(m.start(),m.end(),num(re.match(r'[\d۰-۹٠-٩]+',m.group(0)).group(0))) for m in mk2.finditer(u) if m.start()>=0]
    for q,(off,i) in enumerate(lst[1:],1):
        pn=printed(i);tgt=off/L*len(u)
        c=[x for x in mm if x[2]==pn and (not cuts or x[0]>cuts[-1])] if pn is not None else []
        if c:
            pp=min(c,key=lambda x:abs(x[0]-tgt))[0];cuts.append(pp);used.add(pp);continue
        c=[x for x in ms if x not in used]
        if c:
            pp=min(c,key=lambda x:abs(x-tgt))
            if abs(pp-tgt)<0.3*len(u) and (not cuts or pp>cuts[-1]):cuts.append(pp);used.add(pp);continue
        c=[m.end() for m in re.finditer(r'[۔؟]\s',u) if m.end()>8]
        if c:
            kind='sentence';pp=min(c,key=lambda x:abs(x-tgt))
            if (not cuts or pp>cuts[-1]) and pp<len(u)-8:cuts.append(pp);continue
        ok=False;break
    if not ok:st['lost']+=1;out[lst[0][1]]=htxt+u;continue
    st[kind]+=1;pts=[0]+cuts+[len(u)]
    for q,(off,i) in enumerate(lst):out[i]=(htxt if q==0 else '')+re.sub(r'^\s*[\d۰-۹٠-٩]{1,5}\s*[-–۔]\s+','',u[pts[q]:pts[q+1]].strip())
for i,lst in mrows.items():
    if i not in out and i not in rowent: pass
    base=[(0,rowent[i][0])] if i in rowent and rowent[i][1]==0 else []
    parts=[]
    for off,j in sorted(base+lst):
        h,u=strip_head(E_[j]);parts.append(('§'+h+'\n' if h and len(h)<400 and re.sub(r'\s+','',h)!=prevh else '')+u)
    if i in out or not base:
        if len(base)==0:out[i]='\n'.join(parts)
        else:out[i]='\n'.join(parts)

FW=set('اور کہ کے ہیں ہے کو سے میں نے کی وہ تم جو پر ہم اس تو کر ہو نہ بے شک یہ کا کہو کریں کیا ہوں تھا تھے گا گی گے'.split())
VR=re.compile(r'﴿([^﴿﴾\n"]{3,}?)﴾');HH=re.compile('[\u064b-\u0652\u0670]');WW=re.compile('[\u0600-\u06ff]+')
def vsub(m):
    c=m.group(1)
    if c.strip().startswith('’’') or len(HH.findall(c))>=2:return m.group(0)
    if sum(1 for w in WW.findall(c) if w in FW)>=2:
        c=c.strip();return '’'+c+'‘' if ('’’' in c or '‘‘' in c) else '’’'+c+'‘‘'
    return m.group(0)
def fixv(t):return VR.sub(vsub,t)
out={i:fixv(t) for i,t in out.items()}
print(st,'headings',heads,'rows with urdu',len(out),'of',len(ids),'rows unmatched',len(miss),'entries unused',len(E_)-len(byent))
json.dump({key:[[i,out[i]] for i in sorted(out)]},open('/tmp/res3_%s.json'%key,'w'),ensure_ascii=False)
json.dump(miss,open('/tmp/miss_%s.json'%key,'w'))
