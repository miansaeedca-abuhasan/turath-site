"""Aligns the 5 JSON files of Jami at-Tirmidhi (Urdu, Gondalvi, Ansar as-Sunnah) to the site rows of `tirmidhi` by Arabic text.
usage: python3 tools/addbook/tirmidhi2/align.py <folder with the 5 JSON>  -> /tmp/tir2/align.json"""
import json,re,sys,os,glob,subprocess
import numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
KEY='tirmidhi'
def norm(s):
    s=re.sub(r'[ً-ٰٟـۖ-ۭ]','',s)
    s=s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ى','ي').replace('ی','ي').replace('ک','ك')
    return ' '.join(re.findall(r'[ء-ي]+',s))
def load(lang):
    out=subprocess.run(['node','-e','''const fs=require('fs'),vm=require('vm');let reg;vm.runInNewContext(fs.readFileSync("coll/index.js","utf8"),{COLLS:a=>{reg=a}});
const e=reg.find(x=>x.key==="%s");let rows=[];for(const [a,b,f] of e.files["%s"])vm.runInNewContext(fs.readFileSync("coll/"+f,"utf8"),{COLLDATA:(k,l,r)=>rows.push(...r)});
console.log(JSON.stringify({rows,sections:e.sections}))'''%(KEY,lang)],capture_output=True,text=True,check=True).stdout
    return json.loads(out)
def jsons(d):
    fs=sorted(glob.glob(d+'/*Tirmizi-Urdu-Ansar-us-Sunnah-0*.json'),key=lambda f:f[-7:])
    return [json.load(open(f,encoding='utf8')) for f in fs]
def hadiths(vols):
    hs=[]
    for vi,v in enumerate(vols):
        for ki,k in enumerate(v['kutub']):
            for bi,b in enumerate(k['abwab']):
                for h in b['ahadith']:hs.append((vi,ki,bi,h))
    return hs
def shingles(t):
    w=norm(t).split();return set(zip(w,w[1:],w[2:])) if len(w)>2 else set(w)
def align(A,hs):
    S=[shingles(r[1]) for r in A['rows']];J=[shingles(h['arabic']) for *_,h in hs];n,m=len(S),len(J)
    M=np.zeros((n,m),dtype=np.float32);inv={}
    for j,s in enumerate(J):
        for g in s:inv.setdefault(g,[]).append(j)
    for i,s in enumerate(S):
        cnt={}
        for g in s:
            for j in inv.get(g,()):cnt[j]=cnt.get(j,0)+1
        for j,c in cnt.items():M[i,j]=c/(len(s)+len(J[j])-c)
    dp=np.zeros((n+1,m+1),dtype=np.float32);bt=np.zeros((n+1,m+1),dtype=np.int8)
    for i in range(1,n+1):
        for j in range(1,m+1):
            b=dp[i-1][j-1]+M[i-1,j-1];k=0
            if dp[i-1][j]>b:b=dp[i-1][j];k=1
            if dp[i][j-1]>b:b=dp[i][j-1];k=2
            dp[i,j]=b;bt[i,j]=k
    i,j=n,m;pj={}
    while i>0 and j>0:
        k=bt[i,j]
        if k==0:pj[j-1]=(i-1,float(M[i-1,j-1]));i-=1;j-=1
        elif k==1:i-=1
        else:j-=1
    return pj,M
if __name__=='__main__':
    A=load('ar');vols=jsons(sys.argv[1]);hs=hadiths(vols)
    pj,M=align(A,hs)
    print('rows',len(A['rows']),'json hadith',len(hs),'matched',len(pj))
    low=[(j,round(s,2)) for j,(i,s) in pj.items() if s<0.3]
    print('low score (<0.3):',len(low))
    rows_hit={i for i,_ in pj.values()}
    print('site rows with no hadith:',len([i for i in range(len(A['rows'])) if i not in rows_hit]))
    print('json hadith unmatched:',len([j for j in range(len(hs)) if j not in pj]))
    os.makedirs('/tmp/tir2',exist_ok=True)
    json.dump({'pj':{str(j):[i,s] for j,(i,s) in pj.items()}},open('/tmp/tir2/align.json','w'))
