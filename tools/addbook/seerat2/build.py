#!/usr/bin/env python3
"""Seerat Encyclopedia, revised 6-volume edition (owner files vol1..6_Corrected.json + image zips, 01-12-2026) -> coll book `seeratency`
(replaces the old 10-file edition). usage: build.py <folder with volN_Corrected.json> <folder with the page pictures vol<N>_p<NNNN>.jpg>
JSON page == printed page. Row 1 = contents (babs of each volume, each with its own entry list), then one row per printed page.
Then: tools/order_tail.py, tools/rehash.py, bump sw.js."""
import os,sys,re,json,glob,hashlib,collections,difflib
SRC=sys.argv[1];IMGSRC=sys.argv[2] if len(sys.argv)>2 else None
HERE=os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.join(HERE,'..','..','..'))
sys.path.insert(0,'tools/pages');sys.path.insert(0,HERE)
from clean import *
import importlib.util
KEY='seeratency'
exec(open('tools/addbook/seerat2/quotes.py',encoding='utf8').read())
def fixhon(l):
    return re.sub(r'صلى\s*الله\s*عليه\s*(?:و\s*)?سلم','صلی اللہ علیہ وسلم',l) if re.search('[ٹڈڑںےہھیکگچپژۃ]',l) else l
def fixt(t): return re.sub(r'صلى\s*الله\s*عليه\s*وسلم','صلی اللہ علیہ وسلم',t).replace('حجة','حجۃ').replace('  ',' ').strip()
def babno(l):
    m=re.fullmatch(r'باب\s*[:：]?\s*([\d۰-۹٠-٩]+)\s*',l)
    return int(m.group(1).translate(DIG)) if m else None
rows=[];secs=[];pgv=[];toc=[];rep=[];imgs=set()
for v in range(1,7):
    d=json.load(open(glob.glob('%s/*vol%d_Corrected.json'%(SRC,v))[0],encoding='utf8'));P={x['page']:x for x in d['pages']}
    fp0,fp1=d['fehrist_pages'];last=max(P)
    babs=[b for b in d['fehrist'] if not (v==1 and b['bab']=='طلوع آفتاب نبوت')]
    bt=[re.sub(r'^باب\s*[:：]?\s*[\d۰-۹]+\s*[:：]?\s*','',fixt(b['bab'])) for b in babs]
    topics={};bypage=collections.defaultdict(list)
    for b in d['fehrist']:
        for e in b['entries']: topics[norm(fixt(e['topic']))]=1;bypage[e['page']].append(norm(fixt(e['topic'])))
    # openers
    chap=0;opener={};
    def rawfirst(p):
        L=[l.strip() for l in P[p]['main'].split('\n') if l.strip()];L=[l for i,l in enumerate(L) if not (i<5 and is_noise_line(l,p))]
        return L
    for p in range(fp1+1,last+1):
        L=rawfirst(p)
        if not L: continue
        n=babno(L[0]) if not re.fullmatch(r'باب',L[0]) else (babno('باب '+L[1]) if len(L)>1 else None)
        if n==chap+1 and chap<len(babs):
            chap+=1;opener[p]=chap
    assert chap==len(babs),(v,chap,len(babs),opener)
    # front part pages: 1,2,4,5 (page 3 = publisher addresses -> copyright line only), contents pages dropped
    pages=[p for p in (1,2,3,4,5) if p in P]+list(range(fp1+1,last+1))
    # running-head frequency
    cl={};fc=collections.Counter()
    for p in pages:
        cur=max([b for q,b in opener.items() if q<=p] or [0])
        L=clean(P[p]['main'].split('\n'),p,cur,opener.get(p) and 0)
        if p in opener:
            L=[l for l in [x.strip() for x in P[p]['main'].split('\n') if x.strip()]]
            L=[l for i,l in enumerate(L) if not (i<6 and is_noise_line(l,p))]
        cl[p]=L
        if L: fc[norm(L[0])]+=1
    run={k for k,c in fc.items() if c>=5 and k not in (norm('اس باب میں'),norm('باب'))}
    for p in pages:
        L=cl[p]
        if L and norm(L[0]) in run and p not in opener: L=L[1:]
        # page-number line then running title (no « |»)
        cl[p]=L
    sec_start=len(rows)+1;cursec=None
    pages=[p for p in pages if not (len(cl[p])<12 and re.search('darussalam',' '.join(cl[p]),re.I) and p>5)]   # back covers (publisher ad / ISBN / web address)
    for p in pages:
        L=cl[p];e=P[p]
        # owner 01-12-2026: vol 1 pp.2-3 (running head, copyright/address) are removed; p.1 loses the publisher lines and is a centred starred cover;
        # p.4 (credits page) is shown as the owner's picture (installed by hand as vol1_p0004.jpg)
        if v==1 and p in (2,3): continue
        # owner 01-12-2026: the JSON breaks many running paragraphs in the middle of a sentence (line wraps) -> join them.
        # Not joined: headings, verses/vocalised Arabic, list markers, footnote-like lines, short lines, the cover page.
        if not (v==1 and p<=4):
            M=[]
            for l in L:
                if M:
                    a=M[-1]
                    hd=lambda x:x.rstrip().endswith('|') or norm(fixt(x)) in topics or babno(x) or x.startswith(('﴿','«','[','•','■','§')) or re.match(r'^\(?[\d۰-۹]+[\)\-\.۔]',x)
                    if (len(a)>60 and not re.search(r'[۔\.؟\?!:؛\|\)\]»”“’‘﴾"…]\s*$',a) and not hd(a) and not hd(l)
                        and len(re.findall('[\u064B-\u0652]',a))<8 and len(re.findall('[\u064B-\u0652]',l))<8 and not a.startswith('﴿')):
                        M[-1]=a.rstrip()+' '+l.lstrip();continue
                M.append(l)
            L=M
        if v==1 and p==1: L=[l for l in L if not re.search(r'دار\s*السلام|جلد|DARUSSALAM',l,re.I)]
        if v==1 and p==4: L=['[تصویر]']
        if p==3: L=[l for l in L if 'حقوق' in l][:1]
        sect=None
        if p in opener:
            k=opener[p];sect='جلد %d — باب %d: %s'%(v,k,bt[k-1])
            # normalise opener lines
            if L and L[0]=='باب': L=['باب %d'%k]+L[2:]
            elif L and babno(L[0]): L[0]='باب %d'%k
        elif cursec is None and p==pages[0]: sect='جلد %d — ابتدائی صفحات'%v
        elif p==fp1+1 and p not in opener: sect='جلد %d — %s'%(v,fixt(d['fehrist'][0]['bab']))
        if sect:
            if secs: secs[-1][3]=len(rows)
            secs.append([None,sect,len(rows)+1,0,'']);cursec=sect
        out=[]
        for j,l in enumerate(L):
            l=fixhon(quotes(l))
            h=None
            if l.endswith(' |') or l.endswith('|'): h=l.rstrip('| ').strip()
            elif 3<len(l)<110 and not (j==0 and p in opener) and (norm(fixt(l)) in topics or (len(l)<90 and not re.search(r'[۔:؟]$',l) and any(difflib.SequenceMatcher(None,norm(fixt(l)),c).ratio()>=.84 for c in bypage.get(p,[])))): h=l
            if h and not (j<3 and p in opener and (babno(h) or h==L[j] and j>0 and False)):
                out.append('§'+fixt(h))
            else: out.append(l)
        for j in range(1,len(out)):
            if out[j-1].startswith('﴿') and re.match(r'^«.*»(\(\d+\))?$',out[j]):
                m=re.match(r'^«(.*)»(\(\d+\))?$',out[j]);out[j]='’’'+m.group(1)+'‘‘'+(m.group(2) or '')
        ext={'v':v*100000+p}
        fn=[]
        for f in e['footnotes']:
            t=fixhon(f['text'].strip())
            fn.append(('(%d) '%f['n'] if f.get('n') else '')+t)
        if fn: ext['fn']='\n'.join(fn)
        nm='vol%d_p%04d.jpg'%(v,p)
        if IMGSRC and os.path.exists(os.path.join(IMGSRC,nm)): ext['im']=[nm];imgs.add(nm)
        if p in opener: ext['bab']=opener[p]
        if v==1 and p==1: ext['cov']=1
        if v==1 and p==4: ext['mp']=1
        if not out and not fn: imgs.discard(nm); continue   # blank page (also ruled note pages)
        rows.append([len(rows)+1,'\n'.join(out),'',ext]);pgv.append(v*100000+p)
    # toc of this volume
    pr={}
    for r in rows:
        if r[3]['v']//100000==v: pr[r[3]['v']%100000]=r[0]
    def rowof(pg):
        k=pg
        while k not in pr and k>0: k-=1
        return pr.get(k,pr[min(pr)])
    grp=[]
    for i,b in enumerate(d['fehrist']):
        if v==1 and i==0: title='';num=0;orow=rowof(37)
        else:
            k=i+(0 if v==1 else 1)-(1 if v==1 else 0)
            num=i if v==1 else i+1;title=re.sub(r'^باب\s*[:：]?\s*[\d۰-۹]+\s*[:：]?\s*','',fixt(b['bab']));orow=rowof([q for q,x in opener.items() if x==num][0])
        if v==1 and i==0: title=fixt(b['bab'])
        ents=[[fixt(e['topic']),rowof(e['page']),e['page']] for e in b['entries']]
        grp.append([num,title,orow,ents])
    toc.append(['جلد %d'%v,grp])
secs[-1][3]=len(rows)
for i,s in enumerate(secs): s[0]=i+1
# row 1 = contents, shift
for r in rows: r[0]+=1
for s in secs: s[2]+=1;s[3]+=1
for g in toc:
    for b in g[1]:
        b[2]+=1
        for e in b[3]: e[1]+=1
rows.insert(0,[1,'§فہرست','',{'v':0,'toc':toc}]);pgv.insert(0,None)
secs.insert(0,[0,'فہرست',1,1,''])
for i,s in enumerate(secs): s[0]=i+1
def jd(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
for fn in glob.glob('coll/%s_*'%KEY): os.remove(fn)
for fn in glob.glob('coll/pg/%s_*'%KEY): os.remove(fn)
fl=[];cur=[];size=0
def flush():
    global cur,size
    if not cur: return
    body='COLLDATA("%s","ur",%s)'%(KEY,jd(cur));h=hashlib.md5(body.encode()).hexdigest();name='%s_ur_%d_%s.js'%(KEY,len(fl)+1,h[:6])
    open('coll/'+name,'w',encoding='utf-8').write(body);fl.append([cur[0][0],cur[-1][0],name,len(body.encode()),h[:10]]);cur=[];size=0
for r in rows:
    cur.append(r);size+=len(r[1])+len(r[3].get('fn',''))+(len(jd(r[3]['toc'])) if 'toc' in r[3] else 0)
    if size>90000: flush()
flush()
import align
R=[[r[0]] for r in rows]
pgfile,pgsz=align.write(KEY,R,[None if x is None else (x//100000,x%100000) for x in pgv])
entry={"key":KEY,"ar":"سیرت انسائیکلوپیڈیا (اللؤلؤ المكنون)","ur":"سیرت انسائیکلوپیڈیا (اللؤلؤ المکنون)","en":"Seerat Encyclopedia (al-Lu'lu' al-Maknun)",
"sub":{"ur":"6 جلدیں (نظر ثانی شدہ ایڈیشن) — نگران اعلیٰ: عبدالمالک مجاہد؛ دار السلام","ar":"6 مجلدات (طبعة منقحة) — إشراف: عبد المالك مجاهد؛ دار السلام","en":"6 volumes (revised edition) — supervised by Abdul Malik Mujahid; Darussalam"},
"sections":secs,"prose":True,"langs":["ur"],"files":{"ur":[[a,b,n] for a,b,n,_,_ in fl]},"count":len(rows),"pg":pgfile,
"pub":{"ur":"دار السلام","ar":"دار السلام","en":"Darussalam"},"showpub":True}
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);A=[e for e in A if e['key']!=KEY];A.append(entry)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8'));o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
ff=[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in fl]+[['coll/pg/'+pgfile,hashlib.md5(open('coll/pg/'+pgfile,'rb').read()).hexdigest()[:10],'coll/pg/'+pgfile,pgsz]]
o['groups'].append({"id":"c_"+KEY,"n":{"ur":entry['ur'],"en":entry['en'],"ar":entry['ar']},"k":"books","f":ff,"b":sum(x[3] for x in ff)})
open('offline.json','w',encoding='utf-8').write(jd(o))
open('tools/addbook/seerat2/images.json','w').write(jd(sorted(imgs)))
print('rows',len(rows),'sections',len(secs),'images',len(imgs),'files',len(fl))
