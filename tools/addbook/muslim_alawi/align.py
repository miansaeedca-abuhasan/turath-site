# Aligns the rows of Tuhfat al-Muslim (Alawi) with the site's Sahih Muslim rows (book order, banded DP on Arabic text similarity)
import json,glob,re,sys,unicodedata
SRC=sys.argv[1]
def load(pat):
    rows={}
    for f in sorted(glob.glob(pat)):
        s=open(f,encoding='utf-8').read()
        for r in json.loads(s[s.index(',[[')+1:s.rindex(')')]): rows[r[0]]=r
    return rows
def norm(t):
    t=unicodedata.normalize('NFKD',t)
    t=re.sub('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]','',t)
    t=t.translate(str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي','ک':'ك','ی':'ي','ہ':'ه','ھ':'ه'}))
    return re.findall('[\u0621-\u064a]+',t)
d=json.load(open(SRC,encoding='utf-8'))
H=[(i,x) for i,x in enumerate(d) if 'arabic' in x]
A=[set(norm(x['arabic'])) for _,x in H]
ar=load('coll/muslim_ar_*.js'); ids=sorted(ar)
B=[set(norm(ar[i][1])) for i in ids]
n,m=len(A),len(B)
def sc(i,j):
    a,b=A[i],B[j]
    if not a or not b:return 0
    return len(a&b)/len(a|b)
W=140;GAP=0.25
NEG=-1e9
import array
# DP over band: dp[i][j]
prev={};back=[]
band=lambda i:(max(0,int(i*m/n)-W),min(m,int(i*m/n)+W+1))
dp=[];bk=[]
lo0,hi0=band(0)
row={j:(sc(0,j)) for j in range(lo0,hi0)}
# allow skipping leading B rows
dp.append(row);bk.append({j:('s' if True else '') for j in row})
for i in range(1,n):
    lo,hi=band(i);row={};b={}
    pr=dp[-1]
    for j in range(lo,hi):
        best=NEG;w=None
        s=sc(i,j)
        # diag: i-1,j-1
        if (j-1) in pr and pr[j-1]+s>best: best=pr[j-1]+s;w='d'
        # A row i unmatched-skip? handled by 'up': i-1,j (A consumed, B not) = A-gap; here pair i with nothing
        if j in pr and pr[j]-GAP>best: best=pr[j]-GAP;w='u'   # A_i unmatched (j stays)
        if (j-1) in row and row[j-1]-GAP>best: best=row[j-1]-GAP;w='l'   # B_j unmatched
        if best>NEG:
            row[j]=best;b[j]=w
    dp.append(row);bk.append(b)
# end: best j in last row
j=max(dp[-1],key=lambda k:dp[-1][k]);i=n-1
pair={}
while i>=0 and j>=0:
    w=bk[i].get(j)
    if w=='d':
        pair[i]=j;i-=1;j-=1
    elif w=='u':
        i-=1
    elif w=='l':
        j-=1
    else:break
res={}
low=0
for i,j in pair.items():
    s=sc(i,j)
    res[H[i][0]]=(ids[j],round(s,3))
json.dump(res,open('/tmp/mal_align.json','w'))
import collections
print(len(res),'of',n,'matched; B rows',m)
hist=collections.Counter(int(v[1]*10) for v in res.values());print(sorted(hist.items()))

# second pass: unmatched rows inside a gap, paired in order with the free site rows of that gap (count must be equal or the best score >= 0.2)
idx={i:k for k,i in enumerate(ids)}
H2=[h for h,_ in H]
mi={h:k for k,h in enumerate(H2)}
used={v[0] for v in res.values()}
new={}
k=0
while k<n:
    h=H2[k]
    if h in res: k+=1;continue
    s=k
    while k<n and H2[k] not in res:k+=1
    e=k  # unmatched A rows s..e-1
    jp=res[H2[s-1]][0] if s>0 else 0
    jn=res[H2[e]][0] if e<n else 10**9
    free=[j for j in ids if jp<j<jn and j not in used]
    if not free:continue
    for a in range(s,e):
        best=None
        for j in free:
            if j in new.values():continue
            v=sc(a,idx[j])
            if v>=0.2 and (best is None or v>best[1]):best=(j,v)
        if best:new[H2[a]]=best[0];res[H2[a]]=(best[0],round(best[1],3));used.add(best[0])
print('second pass +',len(new),'total',len(res))
json.dump(res,open('/tmp/mal_align.json','w'))
