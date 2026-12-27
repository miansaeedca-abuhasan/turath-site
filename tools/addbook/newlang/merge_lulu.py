#!/usr/bin/env python3
"""Owner 27-12-2026: «اللؤلؤ والمرجان (متفق علیہ)» (lulu, English, 1910 rows with isnad) and «اللؤلؤ والمرجان» (lulumarjan, 10 languages, 1906 hadith) are the SAME work.
The English layer is copied onto the lulumarjan rows (monotone alignment by Arabic 3-word shingles, offset 0..4): lulu rows 950-953 are ONE hadith (Zainab / Umm Habiba, 3 narrations) and row 1591 repeats row 1590."""
import json,sys,re,collections
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A}
def rows(k,l):
    r=[];[r.extend(m.load('coll/'+x[2])) for x in K[k]['files'][l]];return r
a={r[0]:r[1] for r in rows('lulu','ar')};b={r[0]:r[1] for r in rows('lulumarjan','ar')};en={r[0]:r[1] for r in rows('lulu','en')}
def W(t):
    t=re.sub(r'[\u064b-\u065f\u0670ـ]','',t);t=re.sub(r'[أإآ]','ا',t);t=t.replace('ى','ي').replace('ة','ه')
    return re.findall(r'[\u0621-\u064a]+',t)
SH=3
sa={k:set(tuple(W(v)[i:i+SH]) for i in range(max(0,len(W(v))-SH+1))) for k,v in a.items()}
N=len(b);O=5
def sc(k,o):
    w=W(b[k])[5:];s={tuple(w[i:i+SH]) for i in range(max(0,len(w)-SH+1))}
    return len(s&sa[k+o])/len(s) if s and k+o in sa else 0
S=[[sc(k,o) for o in range(O)] for k in range(1,N+1)]
dp=[[-1e9]*O for _ in range(N)];bp=[[0]*O for _ in range(N)]
for o in range(O): dp[0][o]=S[0][o]
for i in range(1,N):
    for o in range(O):
        p=max(range(o+1),key=lambda q:dp[i-1][q]);dp[i][o]=dp[i-1][p]+S[i][o];bp[i][o]=p
o=max(range(O),key=lambda q:dp[N-1][q]);off=[0]*N
for i in range(N-1,-1,-1): off[i]=o;o=bp[i][o]
assert [(i+1,off[i]) for i in range(N) if i==0 or off[i]!=off[i-1]]==[(1,0),(950,3),(1588,4)],'unexpected alignment'
assert en[1590]==en[1591],'1591 is not a duplicate'
out=[]
for k in range(1,N+1):
    ids=[k+off[k-1]]
    if k==950: ids=[950,951,952,953]
    out.append([k,'\n'.join(en[i] for i in ids)])
print('en rows',len(out))
B=K['lulumarjan'];fl=lib.write_files('lulumarjan','en',out);B['files']['en']=[[x,y,n] for x,y,n,_,_ in fl]
if 'en' not in B['langs']: B['langs'].insert(B['langs'].index('ur')+1,'en')
B['author']=K['lulu'].get('author')
o=json.load(open('offline.json',encoding='utf-8'));G=[x for x in o['groups'] if x['id']=='c_lulumarjan']
for g in G:
  g['f']=[x for x in g['f'] if not re.search(r'coll/lulumarjan_en_',x[0])]+[['coll/'+n,h,'coll/'+n,sz] for x,y,n,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o))
