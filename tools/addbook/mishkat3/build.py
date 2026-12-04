"""Mishkat al-Masabih — three Urdu editions in ONE book (owner 03-12-2026).
Editions (ids): g = Gohar (Maktaba Islamiyya, Zubair Ali Zai takhrij), s = Sadiq Khalil (Maktaba Muhammadiyya), b = Bastawi (Anwar al-Masabih, Maktaba Qudusiyya).
Usage: python3 tools/addbook/mishkat3/build.py <Gohar Vol1> <Gohar Vol2> <Gohar Vol3> <Sadiq folder with the 5 Mishkat-ul-Masabih_Vol*_Mukammal.json>
(then tools/rehash.py, bump sw.js).  Every edition's hadith is matched to the site's Arabic row by Arabic text (3-word shingles, same kitab range);
kitab al-Adab and ar-Riqaq (not in the site's Arabic at all) are appended as new rows 5307.. from Gohar's Arabic.
Row layout in coll/mishkat_ur_*:  [id, text of the FIRST edition that has the hadith, "", ex]  ex = {ed:'gsb' letters in order, k:Gohar takhrij, e:wudahat of the first,
o:{letter:[text, wudahat]} for the other editions}.  A hadith found in one edition only has ed with one letter."""
import json,re,sys,os,hashlib,collections,glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
KEY='mishkat'
def loadreg():
    s=open('coll/index.js',encoding='utf8').read();return json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
REG=loadreg()
def rows_of(key,lang):
    E=[x for x in REG if x['key']==key][0];o=[]
    for a,b,fn in E['files'][lang]:
        t=open('coll/'+fn,encoding='utf8').read();o+=json.loads(re.search(r'COLLDATA\("[^"]+","[^"]+",(.*)\)\s*;?\s*$',t,re.S).group(1))
    return o
E=[x for x in REG if x['key']==KEY][0]
ar=[r for r in rows_of(KEY,'ar') if r[0]<=5306]      # (re-running: only the original rows)
def norm(x):
    x=re.sub(r'[ً-ٰٟۖ-ۭـ]','',x)
    x=x.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ی','ي').replace('ک','ك').replace('ہ','ه').replace('ۃ','ه').replace('ھ','ه')
    x=re.sub(r'صلي الله عليه وسلم|رضي الله عنه|رضي الله عنهما|رضي الله عنها|رضي الله عنهم','',x)
    x=re.sub(r'[^ء-ي ]',' ',x);return re.sub(r'\s+',' ',x).strip()
def grams(x,n=3):
    w=x.split();return set(' '.join(w[i:i+n]) for i in range(max(1,len(w)-n+1)))
AG=[grams(norm(r[1])) for r in ar]
inv=collections.defaultdict(list)
for j,g in enumerate(AG):
    for x in g:inv[x].append(j)
RG=[('مقدمہ',0,0),('الايمان|الإيمان',1,187),('العلم',188,261),('الطهار',262,519),('الصلو|الصلا',520,1440),('الجنائز',1441,1683),('الزكو|الزكا',1684,1863),('الصوم',1864,2011),('فضايل القران|فضائل القرآن|فضائل القران|فَضَائِلِ الْقُرْآنِ',2012,2123),('الدعوات',2124,2395),('المناسك',2396,2641),('البيوع',2642,2915),('الفر[اآ]ئض',2916,2952),('النكاح',2953,3245),('العتق',3246,3308),('القصاص',3309,3408),('الحدود',3409,3502),('الإمارة|الامارة',3503,3623),('الجهاد',3624,3896),('الصيد',3897,3989),('الأطعمة|الاطعمة',3990,4124),('اللباس',4125,4322),('الطب',4323,4410),('الرؤيا|الرويا',4411,4430),('الفتن',4431,4571),('أحوال القيامة|احوال القيامة|أَحْوَالِ',4572,4778),('الفضائل والشمائل|الْفَضَائِلِ',4779,5305)]
def rng(name):
    n=re.sub(r'[ً-ٰٟ]','',name)
    if name.startswith('مقدمہ'):return (0,0)
    for pat,a,b in RG:
        if re.search(re.sub(r'[ً-ٰٟ]','',pat),n):return (a,b)
    return None
def match(items,ranges=None,thr=0.45):
    """items: list of arabic strings; ranges: list of (a,b) or None; returns {i:j}"""
    cands=[]
    for i,t in enumerate(items):
        r=ranges[i] if ranges else (0,len(ar)-1)
        if r is None:continue
        g=grams(norm(t));cnt=collections.Counter()
        for x in g:
            for j in inv.get(x,[]):
                if r[0]<=j<=r[1]:cnt[j]+=1
        for j,c in cnt.most_common(4):cands.append((c/max(1,min(len(AG[j]),len(g))),i,j))
    cands.sort(reverse=True);uN=set();uO=set();mp={}
    for sc,i,j in cands:
        if i in uN or j in uO or sc<thr:continue
        mp[i]=j;uN.add(i);uO.add(j)
    pend=[(sc,i,j) for sc,i,j in cands if 0.28<=sc<thr and i not in uN and j not in uO];pend.sort(reverse=True)
    for sc,i,j in pend:
        if i in uN or j in uO:continue
        lo=max([mp[k] for k in mp if k<i],default=-1);hi=min([mp[k] for k in mp if k>i],default=10**9)
        if lo<j<hi:mp[i]=j;uN.add(i);uO.add(j)
    return mp
def quotes(t):
    if sum(t.count(c) for c in '“”"')%2:return t
    out=[];op=True
    for ch in t:
        if ch in '“”"':out.append('’’' if op else '‘‘');op=not op
        else:out.append(ch)
    return ''.join(out)
D=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
# ---------------- Gohar
G=[]
for f in sys.argv[1:4]:
    d=json.load(open(f,encoding='utf8'))
    for k in d['kutub']:
        for b in k['abwab']:
            for h in b['hadiths']:G.append((k['name'],h))
gmp=match([h['arabic'] for k,h in G],[rng(k) for k,h in G])
# ---------------- Sadiq Khalil
HEAD=re.compile(r'^(الْفَصْلُ|الفصل|پہلی فصل|دوسری فصل|تیسری فصل|بَابُ|باب|كِتَابُ|کتاب)')
SK=[];cur=None
for f in sorted(glob.glob(os.path.join(sys.argv[4],'*Mishkat-ul-Masabih_Vol[1-5]_Mukammal.json')),key=lambda p:re.search(r'Vol(\d)',p).group(1)):
    for p in json.load(open(f,encoding='utf8')):
        for ln in p['content'].split('\n'):
            m=re.match(r'^([۰-۹]+) - \(([۰-۹]+)\) (.*)',ln)
            if m:cur={'n':int(m[1].translate(D)),'lines':[m[3]]};SK.append(cur)
            elif cur is not None:cur['lines'].append(ln)
for h in SK:
    L=h['lines'];i=next((k for k,l in enumerate(L) if re.match(r'^[۰-۹]+\s*:',l)),None)
    if i is None:ar_=L[0];ur=L[1:]
    else:ar_=' '.join(L[:i]);ur=L[i:];ur[0]=re.sub(r'^[۰-۹]+\s*:\s*','',ur[0])
    w=[]
    for k,l in enumerate(ur):
        if re.match(r'^وضاحت',l):w=ur[k:];ur=ur[:k];break
    while ur and HEAD.match(ur[-1]) and len(ur[-1])<40:ur.pop()
    if not w:                                   # a heading line may also close the wudahat
        pass
    while w and HEAD.match(w[-1]) and len(w[-1])<40:w.pop()
    h['ar']=ar_;h['ur']='\n'.join(x for x in ur if x.strip());h['w']='\n'.join(w)
smp=match([h['ar'] for h in SK])
# ---------------- Bastawi (Anwar al-Masabih, site book anwarmasabihur)
bar=rows_of('anwarmasabihur','ar');bur={r[0]:r for r in rows_of('anwarmasabihur','ur')}
bmp=match([r[1] for r in bar])
def BN_(t):return re.sub(r'^\s*\([۰-۹0-9]+\)\s*','',t.strip())
# ---------------- assemble per site row
ED={}   # site row id -> {letter:[text,wud,takhrij]}
def put(i,L,text,wud='',tk=''):ED.setdefault(i,{})[L]=[text,wud,tk]
for i,j in gmp.items():
    k,h=G[i];tx=quotes(h['urdu'].strip()).replace('حضرت عثمان رضی اللہ عنہ','سیدنا عثمان رضی اللہ عنہ')
    put(ar[j][0],'g',tx,str(h.get('sharh','')).strip(),h['takhrij'].strip())
for i,j in smp.items():
    if SK[i]['ur'].strip():put(ar[j][0],'s',quotes(SK[i]['ur']),SK[i]['w'])
def bx(r):
    x=r[3] if len(r)>3 and isinstance(r[3],dict) else {}
    return str(x.get('e','')).strip(),str(x.get('k','')).strip()
for i,j in bmp.items():
    r=bur.get(bar[i][0])
    if r and r[1].strip():
        e_,k_=bx(r);put(ar[j][0],'b',BN_(r[1]),e_,k_)
# ---------------- Adab / Riqaq (not in the site's Arabic) -> new rows
def isnew(k):return bool(re.search(r'آداب|الآداب|الْآدَابِ|رقاق|الرِّقَاقِ',re.sub(r'[ً-ٰٟ]','',k)) or re.search(r'آداب|رقاق',k))
newG=[i for i,(k,h) in enumerate(G) if i not in gmp and isnew(k)]
secsN=[];newrows=[];newar=[];newan=[]
nid=5307;gnum={}
byletter={}
sk_by_n=collections.defaultdict(list)
for i,h in enumerate(SK):
    if i not in smp:sk_by_n[h['n']].append(i)
def kitabkey(k):return 'adab' if re.search(r'آداب',re.sub(r'[ً-ٰٟ]','',k)) else 'riqaq'
SKnew={}   # Gohar idx -> Sadiq idx
def prefix(x):return norm(x).replace(' ','')[:18]
for i in newG:
    num=int(str(G[i][1]['number']).translate(D))
    for c in sk_by_n.get(num,[]):
        if prefix(SK[c]['ar'])==prefix(G[i][1]['arabic']):SKnew[i]=c
# Sadiq: the rest of the unmatched Sadiq hadith matched to the still free Gohar new ones by Arabic grams
_ng=[grams(norm(G[i][1]['arabic'])) for i in newG];_cs=[]
_used=set(SKnew.values())
for c,h in enumerate(SK):
    if c in smp or c in _used:continue
    g=grams(norm(h['ar']))
    for b,i in enumerate(newG):
        if i in SKnew or not g or not _ng[b]:continue
        sc=len(g&_ng[b])/max(1,min(len(g),len(_ng[b])))
        if sc>=0.45:_cs.append((sc,c,b))
_cs.sort(reverse=True);_uc=set();_ub=set()
for sc,c,b in _cs:
    if c in _uc or b in _ub:continue
    _uc.add(c);_ub.add(b);SKnew[newG[b]]=c
# Bastawi: unmatched Anwar rows matched to Gohar new by Arabic grams
bun=[r for k,r in enumerate(bar) if k not in bmp]
BN={}
if bun:
    NG=[grams(norm(G[i][1]['arabic'])) for i in newG]
    cands=[]
    for a,r in enumerate(bun):
        g=grams(norm(r[1]))
        for b,i in enumerate(newG):
            if not g or not NG[b]:continue
            sc=len(g&NG[b])/max(1,min(len(g),len(NG[b])))
            if sc>=0.45:cands.append((sc,a,b))
    cands.sort(reverse=True);ua=set();ub=set()
    for sc,a,b in cands:
        if a in ua or b in ub:continue
        ua.add(a);ub.add(b);BN[newG[b]]=bun[a]
cur_k=None;first={}
for i in newG:
    k,h=G[i];kk=kitabkey(k)
    if kk!=cur_k:cur_k=kk;first[kk]=nid
    num=int(str(h['number']).translate(D));tx=quotes(h['urdu'].strip())
    ED[nid]={'g':[tx,str(h.get('sharh','')).strip(),h['takhrij'].strip()]}
    if i in SKnew and SK[SKnew[i]]['ur'].strip():ED[nid]['s']=[quotes(SK[SKnew[i]]['ur']),SK[SKnew[i]]['w'],'']
    if i in BN:
        ru=bur.get(BN[i][0])      # the URDU row of that Anwar hadith (the old code took the Arabic row by mistake)
        if ru and ru[1].strip():e_,k_=bx(ru);ED[nid]['b']=[BN_(ru[1]),e_,k_]
    newar.append([nid,h['arabic'].strip()]);newan.append((nid,num))
    nid+=1
last=nid-1
# sections for the new rows
secs=E['sections'][:]
secs=[s for s in secs if s[3]<=5306]
for kk,(en,arn) in (('adab',('The Book of Etiquette','كتاب الآداب')),('riqaq',('The Book of Softening the Hearts','كتاب الرقاق'))):
    ids=[r[0] for r,i in zip(newar,newG) if kitabkey(G[i][0])==kk]
    if ids:secs.append([max(x[0] for x in secs)+1,en,ids[0],ids[-1],arn])
# ---------------- rows of the Urdu file
ORD='gsb';rows=[]
for i in sorted(ED):
    d=ED[i];eds=[c for c in ORD if c in d]
    f=d[eds[0]];ex={}
    if len(eds)>1 or eds[0]!='g':ex['ed']=''.join(eds)
    if 'g' in d and d['g'][2]:ex['k']=d['g'][2]
    if f[1]:ex['e']=f[1]
    if eds[0]=='b' and d['b'][2]:ex['kb']=d['b'][2]       # Bastawi's own takhrij when his edition stands first
    if len(eds)>1:
        ex['o']={c:([d[c][0],d[c][1],d[c][2]] if (d[c][1] or d[c][2]) and c=='b' and d[c][2] else ([d[c][0],d[c][1]] if d[c][1] else [d[c][0]])) for c in eds[1:]}
    rows.append([i,f[0],"",ex] if ex else [i,f[0]])
ids=[r[0] for r in rows];assert len(set(ids))==len(ids)
def writefiles(prefix,lang,rs,limit):
    for f in os.listdir('coll'):
        if f.startswith('%s_%s_'%(KEY,lang)) and f in prefix:os.remove('coll/'+f)
    files=[];cur=[];size=0
    def flush():
        nonlocal cur,size
        if not cur:return
        body='COLLDATA("%s","%s",%s)'%(KEY,lang,json.dumps(cur,ensure_ascii=False,separators=(',',':')))
        h=hashlib.md5(body.encode()).hexdigest();name='%s_%s_%d_%s.js'%(KEY,lang,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf8').write(body)
        files.append([cur[0][0],cur[-1][0],name,len(body.encode()),h[:10]]);cur=[];size=0
    for r in rs:
        cur.append(r);size+=len(r[1])+len(json.dumps(r[3],ensure_ascii=False) if len(r)>3 else '')
        if size>limit:flush()
    flush();return files
oldur=[f for f in os.listdir('coll') if f.startswith(KEY+'_ur_')]
for f in oldur:os.remove('coll/'+f)
uf=writefiles(set(),'ur',rows,90000)
# Arabic: keep the original file, add one file for the new rows
for f in os.listdir('coll'):
    if f.startswith(KEY+'_ar_2_'):os.remove('coll/'+f)
body='COLLDATA("%s","ar",%s)'%(KEY,json.dumps(newar,ensure_ascii=False,separators=(',',':')))
h2=hashlib.md5(body.encode()).hexdigest();an2='%s_ar_2_%s.js'%(KEY,h2[:6]);open('coll/'+an2,'w',encoding='utf8').write(body)
E['files']['ur']=[[a,b,n] for a,b,n,_,_ in uf]
E['files']['ar']=[x for x in E['files']['ar'] if x[1]<=5306]+[[5307,last,an2]]
E['count']=last;E['sections']=secs;E['langs']=['ar','ur','en']
E['trn']={'ur':'ابو انس محمد سرور گوہر'}
E['eds']=[{'id':'g','trn':{'ur':'ابو انس محمد سرور گوہر','en':'Abu Anas Muhammad Sarwar Gohar'},'pub':{'ur':'مکتبہ اسلامیہ، لاہور','ar':'المكتبة الإسلامية، لاهور','en':'Maktaba Islamiyya, Lahore'}},
          {'id':'s','trn':{'ur':'مولانا محمد صادق خلیل','en':'Maulana Muhammad Sadiq Khalil'},'pub':{'ur':'مکتبۃ محمدیہ، چیچہ وطنی','ar':'مكتبة محمدية، تشيتشه وطني','en':'Maktaba Muhammadiyya, Chichawatni'}},
          {'id':'b','trn':{'ur':'مولانا عبدالسلام بستوی','en':'Maulana Abdus-Salam Bastawi'},'pub':{'ur':'مکتبہ قدوسیہ، لاہور','ar':'مكتبة قدوسية، لاهور','en':'Maktaba Qudusiyya, Lahore'}}]
an=E['an'];an['_r']=[x for x in an['_r'] if x[0]<=5306]
for rid,num in newan:
    if an['_r'] and an['_r'][-1][0]+an['_r'][-1][2]==rid and an['_r'][-1][1]+an['_r'][-1][2]==num and rid>5306:an['_r'][-1][2]+=1
    else:an['_r'].append([rid,num,1])
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json'));g=[x for x in o['groups'] if x['id']=='c_'+KEY][0]
g['f']=[x for x in g['f'] if '_ur_' not in x[0] and '_ar_2_' not in x[0]]+[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in uf]+[['coll/'+an2,h2[:10],'coll/'+an2,len(body.encode())]]
g['b']=sum(x[3] for x in g['f'])
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
# report
cnt=collections.Counter(''.join(c for c in ORD if c in d) for d in ED.values())
rep=['Mishkat 3 editions: Gohar %d/%d, Sadiq %d/%d, Bastawi %d/%d matched to site rows; new rows (Adab/Riqaq) %d (Gohar), with Sadiq %d, with Bastawi %d'%(len(gmp),len(G),len(smp),len(SK),len(bmp),len(bar),len(newar),len(SKnew),len(BN)),
     'edition combinations: '+str(dict(cnt))]
ug=[G[i][1]['number'] for i in range(len(G)) if i not in gmp and i not in newG];rep.append('Gohar hadith with no row (not Adab/Riqaq): %d: %s'%(len(ug),' '.join(map(str,ug))))
us=[SK[i]['n'] for i in range(len(SK)) if i not in smp and not any(SKnew.get(g)==i for g in newG)];rep.append('Sadiq hadith without a row: %d: %s'%(len(us),' '.join(map(str,us))))
open('tools/addbook/mishkat3/report.txt','w',encoding='utf8').write('\n'.join(rep))
print('\n'.join(rep[:2]));print(len(rows),'rows',len(uf),'files')
