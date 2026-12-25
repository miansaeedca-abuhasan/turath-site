#!/usr/bin/env python3
"""Owner files Bengali_1/2.zip (24-12-2026): complete Bengali translations of 28 hadith books -> language `bn` of the existing coll books.
Rows are aligned to the site's Arabic rows by 3-word shingles (monotone DP + gap fill). A book that already has Bengali keeps it as tab 1 and gets the new text as tab 2 (`u2`);
rows with no old Bengali take the new text as the only one. usage: bn_merge.py <dir with all the json files> """
import json,sys,re,glob,os
sys.path.insert(0,'tools/addbook/newlang');import lib
MAP={'Al_Lulu_Wal_Marjan':'lulumarjan','Jami_Al_Tirmidhi':'tirmidhi','Musnad_Al_Tayalisi':'tayalisi','Muwatta_Malik':'malik','Riyadh_As_Salihin':'riyad','Sahih_Bukhari':'bukhari','Sahih_Muslim':'muslim','Sunan_Abi_Dawud':'abudawud','Sunan_Al_Nasai':'nasai','Sunan_Ibn_Majah':'ibnmajah',
'Al_Marasil':'marasilabudawud','Al_Muntaqa':'sh13071','Arbaeen_Nawawi':'ibnrajab50','Bulugh_Al_Maram':'bulugh','Daeef_Ahadith':'daeefmajmua','Fazail_Amaal':'virtuesgooddeeds','Musnad_Abd_Ibn_Humayd':'sh13170','Musnad_Abdur_Rahman':'musnadabdurrahman','Musnad_Al_Humaydi':'humaydi','Musnad_Al_Shihab':'musnadshihab','Musnad_Ibn_Mubarak':'musnadibnmubarak','Musnad_Ibn_Umar':'musnadibnumar','Musnad_Imam_Shafii':'musnadshafiiur','Musnad_Ishaq_Ibn_Rahwayh':'musnadishaq','Musnad_Umar_Ibn_Abd_Al_Aziz':'musnadumarabdulaziz','Sahifah_Hammam':'sahifahamamur','Shamail_Al_Tirmidhi':'shamail','Sunan_Al_Shafii':'sunanshafii'}
def load(f):
    t=open(f,encoding='utf8').read();return json.loads(t[t.index('[['):t.rindex(']])')+2])
def norm(s):
    s=re.sub('[\u064b-\u0652\u0640\u0670]','',s);s=re.sub('[إأآٱ]','ا',s);s=s.replace('ى','ي').replace('ة','ه');return re.sub('[^ء-ي ]',' ',s)
def sh(s,n=3):
    w=norm(s).split()
    if len(w)<n: return {tuple(w)} if w else set()
    return set(tuple(w[i:i+n]) for i in range(len(w)-n+1))
def align(ar,E,W=60):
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
                s=sc(i,j);g=v+(s if s>0.3 else -0.2)
                if g>best[i+1].get(j+1,NEG): best[i+1][j+1]=g;bt[i+1][j+1]=0
            if i<n and v-0.5>best[i+1].get(j,NEG): best[i+1][j]=v-0.5;bt[i+1][j]=1
            if j<m and v-0.5>best[i].get(j+1,NEG): best[i][j+1]=v-0.5;bt[i][j+1]=2
    i,j=n,m;P={}
    while i>0 or j>0:
        t=bt[i].get(j,1 if i>0 else 2)
        if i>0 and j>0 and t==0:
            if sc(i-1,j-1)>0.3: P[i-1]=j-1
            i-=1;j-=1
        elif i>0 and (t==1 or j==0): i-=1
        else: j-=1
    anc=sorted(P.items())
    for (k1,e1),(k2,e2) in zip(anc,anc[1:]):
        if k2-k1==e2-e1 and k2-k1>1:
            for t in range(1,k2-k1): P.setdefault(k1+t,e1+t)
    return P
def main(d,only=None):
    s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
    o=json.load(open('offline.json',encoding='utf-8'));rep=[]
    for stem,key in MAP.items():
        if only and key not in only: continue
        f=glob.glob(d+'/**/'+stem+'_Bengali.json',recursive=True)[0];E=json.load(open(f,encoding='utf8'))['entries']
        B=[x for x in A if x['key']==key][0]
        ar=[];[ar.extend(load('coll/'+x[2])) for x in B['files']['ar']]
        P=align(ar,E);old={}
        if 'bn' in B['langs']:
            for x in B['files']['bn']:
                for r in load('coll/'+x[2]): old[r[0]]=r
        rows=[];n2=0;nn=0
        for k,r in enumerate(ar):
            rid=r[0];new=(E[P[k]].get('bengali') or '').strip() if k in P else ''
            ro=old.get(rid)
            if ro and ro[1]:
                if new and new!=ro[1].strip():
                    ext=dict(ro[3]) if len(ro)>3 and isinstance(ro[3],dict) else {};ext['u2']=new
                    rows.append([rid,ro[1],ro[2] if len(ro)>2 else '',ext]);n2+=1
                else: rows.append(ro)
            elif new: rows.append([rid,new]);nn+=1
        fl=lib.write_files(key,'bn',rows)
        B['files']['bn']=[[a,b,n] for a,b,n,_,_ in fl]
        if 'bn' not in B['langs']: B['langs']=B['langs']+['bn']
        if old:
            B['trnx']={'bn':{l:'অনুবাদ ১' if l=='bn' else 'Translation 1' for l in('ur','ar','en','bn','hi','fr','gu')}}
            B['trn2x']={'bn':{l:'অনুবাদ ২' if l=='bn' else 'Translation 2' for l in('ur','ar','en','bn','hi','fr','gu')}}
        gl=[x for x in o['groups'] if x['id']=='c_'+key]
        if gl:
         g=gl[0];g['f']=[x for x in g['f'] if not re.search(r'coll/%s_bn_'%key,x[0])]+[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
        rep.append((key,len(ar),len(E),len(P),len(rows),n2,nn,bool(old)));print(rep[-1],flush=True)
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o))
    json.dump(rep,open('/tmp/bn_report.json','w'))
if __name__=='__main__': main(sys.argv[1],set(sys.argv[2:]) or None)
