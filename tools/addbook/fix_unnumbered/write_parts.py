# executed by shariah.py with --write  (names: units, rows, B, REG, an, old2new, N, nl, KEY, json, os, re)
import hashlib
def md5(b,n): return hashlib.md5(b).hexdigest()[:n]
def b36(n):
    d='0123456789abcdefghijklmnopqrstuvwxyz'
    if n==0: return '0'
    s=''
    while n: s=d[n%36]+s;n//=36
    return s
# ---- rows ------------------------------------------------------------
R=[]
for u in units:
    if u['old']: R.append([u['id'],((u.get('pre') or '')+' '+u['rtext']).strip() if u.get('prefixed') else u['rtext']])
    else: R.append([u['id'],u['text']])
body='COLLDATA("%s","ar",%s)'%(KEY,json.dumps(R,ensure_ascii=False,separators=(',',':')))
fn='%s_ar_1_%s.js'%(KEY,md5(body.encode(),6));[os.remove('coll/'+_o) for _o in OLDFILES];open('coll/'+fn,'w',encoding='utf8').write(body)
files_new={'ar':[[1,N,fn]]}
# ---- jx (cross references to al-Jami: keys = row ids) --------------------
_jx=B['files'].get('jx');jfn=None
if _jx:
    jt=open('coll/'+_jx[0][2],encoding='utf8').read();jd=json.loads(jt[jt.index(',[[')+1:jt.rindex(')')])
    jd=[[old2new[k],v] for k,v in jd];jb='COLLDATA("%s","jx",%s)'%(KEY,json.dumps(jd,ensure_ascii=False,separators=(',',':')))
    jfn='jx_%s_%s.js'%(KEY,md5(jb.encode(),6));os.remove('coll/'+_jx[0][2]);open('coll/'+jfn,'w',encoding='utf8').write(jb)
    files_new['jx']=[[0,10000000,jfn]]
# ---- printed numbers (an) ---------------------------------------------
pn=[(u['id'],u['num']) for u in units if u['num'] is not None]
rr=[]
for i,n in pn:
    if rr and rr[-1][0]+rr[-1][2]==i and rr[-1][1]+rr[-1][2]==n: rr[-1][2]+=1
    else: rr.append([i,n,1])
# ---- sections ------------------------------------------------------------
secs=B['sections'];starts=[];_from=0
for s in secs:
    if s[0]==1: starts.append(1);continue
    ti=nl(s[1])[:40];pos=None
    for k,(h,uidx) in enumerate(H2POS):         # sequential: the same title may occur twice
        if k<_from: continue
        if nl(h)[:40]==ti: pos=uidx;_from=k+1;break
    if pos is None: starts.append(old2new[s[2]]);print('section start by first old row:',s[1][:40]);continue
    starts.append(pos+1)
new_secs=[]
for k,s in enumerate(secs):
    en=starts[k+1]-1 if k+1<len(secs) else N
    new_secs.append([s[0],s[1],starts[k],en]+s[4:])
# every old row must stay inside its old section
for s,ns in zip(secs,new_secs):
    assert old2new[s[2]]>=ns[2] and old2new[s[3]]<=ns[3],(s[:1],ns[:1])
# ---- chapters (idb/ch) ---------------------------------------------------
if os.path.exists('idb/ch_%s.js'%KEY):
    ct=open('idb/ch_%s.js'%KEY,encoding='utf8').read();pre=ct[:ct.index(',')+1];CH=json.loads(ct[ct.index(',')+1:ct.rindex(')')])
    r=CH['r'];T=CH['t'];C=CH['c']
    def old_chap(row):
        lo,hi,at=0,len(r)//2-1,-1
        while lo<=hi:
            m=(lo+hi)//2
            if r[2*m]<=row: at=m;lo=m+1
            else: hi=m-1
        return -1 if at<0 else r[2*at+1]
    tix={}
    for i,t_ in enumerate(T): tix.setdefault(nl(t_)[:30],i)
    cidx={tuple(c):i for i,c in enumerate(C)}
    chap=[-1]*(N+1);newc=0;unmatched=[]
    for u in units:
        i=u['id']
        if u['old']: chap[i]=old_chap(u['rid']);continue
        c=chap[i-1] if i>1 else -1
        if u.get('h1'):
            title=u['title'];T.append(title);C.append([len(T)-1]);c=len(C)-1;newc+=1
        else:
            for h in u['heads']:
                k=tix.get(nl(h)[:30])
                if k is not None and (k,) in cidx: c=cidx[(k,)]
                elif nl(h)[:30]: unmatched.append(h[:50])
        chap[i]=c
    nr=[];prev=None
    for i in range(1,N+1):
        if chap[i]!=prev: nr+= [i,chap[i]];prev=chap[i]
    CH['r']=nr
    cb=pre+json.dumps(CH,ensure_ascii=False,separators=(',',':'))+');'
    open('idb/ch_%s.js'%KEY,'w',encoding='utf8').write(cb)
    print('chapters: new',newc,'headings with no title in the list:',unmatched)

# ---- registry --------------------------------------------------------------
B['sections']=new_secs;B['files']=files_new;B['count']=N;B['an']={'_r':rr}
nums={i for i,n in pn};B['nn']={str(u['id']):1 for u in units if u['id'] not in nums}
print('rows without printed number (shown with the note mark):',len(B['nn']))
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
# ---- offline.json --------------------------------------------------------------
o=json.load(open('offline.json',encoding='utf8'));g=[g for g in o['groups'] if g['id']=='c_'+KEY][0]
keep=[f for f in g['f'] if '/pg/' in f[0]]
g['f']=[['coll/'+f_,md5(open('coll/'+f_,'rb').read(),10),'coll/'+f_,os.path.getsize('coll/'+f_)] for f_ in ((jfn,fn) if jfn else (fn,))]+keep;g['b']=sum(f[3] for f in g['f'])
open('offline.json','w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
# ---- word index coll/ix: postings of sh13035 -------------------------------------
import unicodedata
def norm(s):
    s=unicodedata.normalize('NFKD',s or '')
    s=re.sub('[ؐ-ًؚ-ٰٟۖ-ۭـ]','',s)
    s=re.sub('[أإآٱ]','ا',s);s=re.sub('[ىی]','ي',s);s=re.sub('[ةۃ]','ه',s);s=s.replace('ک','ك')
    s=re.sub(r'[^\w\s]|_',' ',s).lower();return re.sub(r'\s+',' ',s).strip()
def fnv(w):
    h=0x811c9dc5
    for ch in w: h^=ord(ch);h=(h*0x01000193)&0xffffffff
    return h%512
newpost={}      # bucket -> word -> [ids]
changed_rows={u['id'] for u in units if (not u['old']) or u.get('prefixed')}
for u,rw in zip(units,R):
    if u['id'] in changed_rows:
        for w in dict.fromkeys(norm(rw[1]).split(' ')):
            if w: newpost.setdefault(fnv(w),{}).setdefault(w,[]).append(u['id'])
def enc(ns):
    out=[];prev=0
    for n in ns: out.append(b36(n-prev));prev=n
    return ','.join(out)
def dec(l):
    prev=0;ns=[]
    for x in l.split(','):
        if x[0]=='~': raise Exception('fractional')
        prev+=int(x,36);ns.append(prev)
    return ns
tot=0
for bidx in range(512):
    p='coll/ix/%d.js'%bidx;s=open(p,encoding='utf8').read()
    m=re.match(r'(SIDX\(\d+,)(\{.*\})(,\[.*\]\);?\s*)$',s,re.S);d=json.loads(m.group(2));books=json.loads(m.group(3)[1:].rstrip(');\n '))
    bi=books.index(KEY);bk=b36(bi);ch=0
    for w,v in list(d.items()):
        if v==0 or v is None: continue
        parts=v.split(';');out=[];seen=False
        for part in parts:
            b,l=part.split(':',1)
            if b==bk:
                ns=sorted(set(old2new[x] for x in dec(l)));seen=True
                add=newpost.get(bidx,{}).get(w,[])
                if add: ns=sorted(set(ns)|set(add))
                out.append(bk+':'+enc(ns));ch+=1
            else: out.append(part)
        if not seen and w in newpost.get(bidx,{}): out.append(bk+':'+enc(newpost[bidx][w]));ch+=1
        d[w]=';'.join(out)
    for w,ids in newpost.get(bidx,{}).items():
        if w not in d: d[w]=bk+':'+enc(ids);ch+=1
    if ch:
        open(p,'w',encoding='utf8').write(m.group(1)+json.dumps(d,ensure_ascii=False,separators=(',',':'))+m.group(3));tot+=ch
print('index entries rewritten',tot)
print('written: rows',N,'file',fn)
