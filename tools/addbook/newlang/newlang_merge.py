#!/usr/bin/env python3
"""Owner files English_1/2.zip, french_1/2/3.zip (25-12-2026): complete English / French translations -> language `en` / `fr` of the existing coll books (same method as bn_merge.py).
Rows are aligned to the site's Arabic rows by 3-word shingles (monotone DP + gap fill). A book that already has Bengali keeps it as tab 1 and gets the new text as tab 2 (`u2`);
rows with no old Bengali take the new text as the only one. usage: newlang_merge.py <en|fr> <dir with all the json files> [keys]"""
import json,sys,re,glob,os
sys.path.insert(0,'tools/addbook/newlang');import lib,ncl
MAP={'Al_Lulu_Wal_Marjan':'lulumarjan','Jami_Al_Tirmidhi':'tirmidhi','Musnad_Al_Tayalisi':'tayalisi','Muwatta_Malik':'malik','Riyadh_As_Salihin':'riyad','Sahih_Bukhari':'bukhari','Sahih_Muslim':'muslim','Sunan_Abi_Dawud':'abudawud','Sunan_Al_Nasai':'nasai','Sunan_Ibn_Majah':'ibnmajah',
'Al_Marasil':'marasilabudawud','Al_Muntaqa':'sh13071','Bulugh_Al_Maram':'bulugh','Daeef_Ahadith':'daeefmajmua','Fazail_Amaal':'virtuesgooddeeds','Musnad_Abd_Ibn_Humayd':'sh13170','Musnad_Abdur_Rahman':'musnadabdurrahman','Musnad_Al_Humaydi':'humaydi','Musnad_Al_Shihab':'musnadshihab','Musnad_Ibn_Mubarak':'musnadibnmubarak','Musnad_Ibn_Umar':'musnadibnumar','Musnad_Imam_Shafii':'musnadshafiiur','Musnad_Ishaq_Ibn_Rahwayh':'musnadishaq','Musnad_Umar_Ibn_Abd_Al_Aziz':'musnadumarabdulaziz','Sahifah_Hammam':'sahifahamamur','Shamail_Al_Tirmidhi':'shamail','Sunan_Al_Shafii':'sunanshafii',
'Al_Ahadith_Al_Mukhtarah':'sh10480','Sharh_Maani_Al_Athar':'sh21108','Sharh_Mushkil_Al_Athar':'sh22547','Sunan_Said_Ibn_Mansur':'sh13122','Sunan_Al_Kubra_Bayhaqi':'kubrabayhaqi','Majma_Al_Zawaid':'majma','Musannaf_Ibn_Abi_Shaybah':'sh9944'}
LANGNAME={'en':'English','fr':'French'};FIELD={'en':'english','fr':'french'}
def load(f):
    t=open(f,encoding='utf8').read();return json.loads(t[t.index('[['):t.rindex(']])')+2])
def norm(s):
    s=s.translate(str.maketrans({'ی':'ي','ک':'ك','ہ':'ه','ھ':'ه','ۃ':'ه','ے':'ي','ٗ':'','ٖ':'','ؤ':'و','ئ':'ي'}))
    s=re.sub('[\u064b-\u0652\u0640\u0670]','',s);s=re.sub('[إأآٱ]','ا',s);s=s.replace('ى','ي').replace('ة','ه');return re.sub('[^ء-ي ]',' ',s)
def sh(s,n=3):
    w=norm(s).split()
    if len(w)<n: return {tuple(w)} if w else set()
    return set(tuple(w[i:i+n]) for i in range(len(w)-n+1))
def align(ar,E,W=None):
    """order-free matching: inverted index of 3-word shingles, best entry per row, one row per entry (highest score wins)"""
    from collections import defaultdict
    A=[sh(r[1]) for r in ar];B=[sh(e['arabic']) for e in E]
    ix=defaultdict(list)
    for j,b in enumerate(B):
        for t in b: ix[t].append(j)
    cand=[]
    for i,a in enumerate(A):
        if not a: continue
        cnt=defaultdict(int)
        for t in a:
            l=ix.get(t)
            if l and len(l)<40:
                for j in l: cnt[j]+=1
        for j,c in cnt.items():
            sc=c/min(len(a),len(B[j])) if B[j] else 0
            sc=min(sc,c/max(len(a),len(B[j]))*1.5)
            if sc>0.3: cand.append((sc,i,j))
    cand.sort(reverse=True);P={};used=set()
    for sc,i,j in cand:
        if i in P or j in used: continue
        P[i]=j;used.add(j)
    return P
def _old_align(ar,E,W=60):
    A=[sh(r[1]) for r in ar];B=[sh(e['arabic']) for e in E];n,m=len(A),len(B)
    sc=lambda i,j:(len(A[i]&B[j])/min(len(A[i]),len(B[j]))) if A[i] and B[j] else 0
    NEG=-1e9;best=[dict() for _ in range(n+1)];bt=[dict() for _ in range(n+1)];best[0][0]=0
    ratio=m/max(n,1)
    for i in range(n+1):
        c=int(i*ratio);lo=max(0,c-W);hi=min(m,c+W)
        for j in range(lo,hi+1):
            v=best[i].get(j)
            if v is None: continue
            if i<n and j<m:
                s=sc(i,j);g=v+(s if s>TH else -0.2)
                if g>best[i+1].get(j+1,NEG): best[i+1][j+1]=g;bt[i+1][j+1]=0
            if i<n and v-0.5>best[i+1].get(j,NEG): best[i+1][j]=v-0.5;bt[i+1][j]=1
            if j<m and v-0.5>best[i].get(j+1,NEG): best[i][j+1]=v-0.5;bt[i][j+1]=2
    i,j=n,m;P={}
    while i>0 or j>0:
        t=bt[i].get(j,1 if i>0 else 2)
        if i>0 and j>0 and t==0:
            if sc(i-1,j-1)>TH: P[i-1]=j-1
            i-=1;j-=1
        elif i>0 and (t==1 or j==0): i-=1
        else: j-=1
    anc=sorted(P.items())
    for (k1,e1),(k2,e2) in zip(anc,anc[1:]):
        if k2-k1==e2-e1 and k2-k1>1:
            for t in range(1,k2-k1): P.setdefault(k1+t,e1+t)
    return P
def printed(B,rid):
    an=B.get('an') or {};out=[str(rid)]
    if str(rid) in an: out+= [x.strip() for x in str(an[str(rid)]).replace('،',',').split(',') if x.strip()]
    r=an.get('_r')
    if r:
        if isinstance(r,str): r=json.loads(r)
        for a,b,n in r:
            if a<=rid<a+n: out.append(str(b+rid-a))
    return out
def bynum(B,ar,E):
    idx={}
    for j,e in enumerate(E):
        for t in re.split('[,،]',str(e.get('number'))): idx.setdefault(t.strip(),[]).append(j)
    P={};used=set()
    for k,r in enumerate(ar):
        a=sh(r[1]);best=None;bs=0.3
        for c in printed(B,r[0]):
            for j in idx.get(c,[]):
                if j in used: continue
                b=sh(E[j]['arabic'])
                sc=(len(a&b)/min(len(a),len(b))) if a and b else 0
                if sc>bs: bs=sc;best=j
        if best is not None: P[k]=best;used.add(best)
    return P
def bynum2(B,ar,E,P):
    """rows still unmatched: same printed number AND >=0.55 of the words in common (spelling variants like نا / حدثنا)"""
    idx={}
    for j,e in enumerate(E):
        for t in re.split('[,،]',str(e.get('number'))): idx.setdefault(t.strip(),[]).append(j)
    used=set(P.values());out={}
    for k,r in enumerate(ar):
        if k in P: continue
        a=set(norm(r[1]).split())
        for c in printed(B,r[0]):
            for j in idx.get(c,[]):
                if j in used: continue
                b=set(norm(E[j]['arabic']).split())
                if a and b and len(a&b)/len(a|b)>=0.55: out[k]=j;used.add(j);break
            if k in out: break
    return out
def galign(ar,E,th=0.4):
    """global (non-monotone) matching through a shingle index: each row takes its best entry"""
    from collections import defaultdict
    A=[sh(r[1]) for r in ar];idx=defaultdict(list)
    for i,a in enumerate(A):
        for g in a: idx[g].append(i)
    best={}
    for j,e in enumerate(E):
        B=sh(e['arabic'])
        if not B: continue
        cnt=defaultdict(int)
        for g in B:
            l=idx.get(g)
            if l and len(l)<=40:
                for i in l: cnt[i]+=1
        for i,c in cnt.items():
            sc=c/min(len(A[i]),len(B)) if A[i] else 0
            if sc>=th and sc>best.get(i,(0,))[0]: best[i]=(sc,j)
    return {i:v[1] for i,v in best.items()}
def gmatch(ar,E,th=0.3,maxdf=25):
    import collections
    B=[sh(e['arabic']) for e in E];inv=collections.defaultdict(list)
    for j,b in enumerate(B):
        for t in b: inv[t].append(j)
    out={};used=set();ratio=len(E)/max(len(ar),1)
    for i,r in enumerate(ar):
        a=sh(r[1])
        if not a: continue
        c=collections.Counter()
        for t in a:
            l=inv.get(t)
            if l and len(l)<=maxdf:
                for j in l:c[j]+=1
        cand=sorted(((v/min(len(a),len(B[j])),j) for j,v in c.most_common(8)),reverse=True)
        cand=[x for x in cand if x[0]>=th]
        if not cand: continue
        top=cand[0][0]
        pick=sorted([x for x in cand if x[0]>=top-0.02],key=lambda x:(x[1] in used,abs(x[1]-i*ratio)))[0]
        out[i]=pick[1];used.add(pick[1])
    return out
def main(L,d,only=None):
    s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
    o=json.load(open('offline.json',encoding='utf-8'));rep=[]
    for stem,key in MAP.items():
        if only and key not in only: continue
        f=(glob.glob(d+'/**/'+stem+'_'+LANGNAME[L]+'.json',recursive=True) or [None])[0]
        if not f: continue
        E=json.load(open(f,encoding='utf8'))['entries']
        fn=lambda e:(lambda x:int(x[0]) if x else -1)(re.findall(r'\d+',str(e['number'])))
        nm=[fn(e) for e in E]
        if any(b<a for a,b in zip(nm,nm[1:])): E=sorted(E,key=lambda e:(fn(e)<0,fn(e)))
        B=[x for x in A if x['key']==key][0]
        ar=[];[ar.extend(load('coll/'+x[2])) for x in B['files']['ar']]
        P=gmatch(ar,E);U=set(P.values())
        for fn in (lambda:bynum(B,ar,E),lambda:align(ar,E)):
            for k,j in fn().items():
                if k not in P and j not in U: P[k]=j;U.add(j)
        for k,j in bynum2(B,ar,E,P).items(): P[k]=j;U.add(j)
        for k in list(P):   # never guess: a pair needs >=0.5 shared Arabic shingles
            x=sh(ar[k][1]);y=sh(E[P[k]]['arabic'])
            if (not x or not y or len(x&y)/min(len(x),len(y))<0.5) and len(set(norm(ar[k][1]).split())&set(norm(E[P[k]]['arabic']).split()))/max(1,len(set(norm(ar[k][1]).split())|set(norm(E[P[k]]['arabic']).split())))<0.55: del P[k]
        old={}
        if L in HEADL.get(key,[]) and L in B['langs']:
            for x in B['files'][L]:
                for r in load('coll/'+x[2]): old[r[0]]=r
        rows=[];n2=0;nn=0
        for k,r in enumerate(ar):
            rid=r[0];new=ncl.clean((E[P[k]].get(FIELD[L]) or '').strip()) if k in P else ''
            ro=old.get(rid)
            if ro and ro[1]:
                if new and new!=ro[1].strip():
                    ext=dict(ro[3]) if len(ro)>3 and isinstance(ro[3],dict) else {};ext['u2']=new
                    rows.append([rid,ro[1],ro[2] if len(ro)>2 else '',ext]);n2+=1
                else: rows.append(ro)
            elif new: rows.append([rid,new]);nn+=1
        fl=lib.write_files(key,L,rows)
        B['files'][L]=[[a,b,n] for a,b,n,_,_ in fl]
        if L not in B['langs']: B['langs']=B['langs']+[L]
        if old:
            B.setdefault('trnx',{})[L]={l:'Translation 1' for l in('ur','ar','en','bn','hi','fr','gu')}
            B.setdefault('trn2x',{})[L]={l:'Translation 2' for l in('ur','ar','en','bn','hi','fr','gu')}
        gl=[x for x in o['groups'] if x['id']=='c_'+key]
        if gl:
         g=gl[0];g['f']=[x for x in g['f'] if not re.search(r'coll/%s_%s_'%(key,L),x[0])]+[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
        rep.append((key,len(ar),len(E),len(P),len(rows),n2,nn,bool(old)));print(rep[-1],flush=True)
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o))
    json.dump(rep,open('/tmp/%s_report.json'%L+'','w'))
import subprocess
HEADL={}
def _h():
    t=subprocess.run(['git','show','HEAD:coll/index.js'],capture_output=True,text=True).stdout
    for b in json.loads(t[t.index('(')+1:t.rindex(')')]): HEADL[b['key']]=b.get('langs',[])
_h()
if __name__=='__main__': main(sys.argv[1],sys.argv[2],set(sys.argv[3:]) or None)
