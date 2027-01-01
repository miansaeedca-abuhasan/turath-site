# Tuhfat al-Muslim part 2: missing muqaddima hadith (new section 56), front pieces (intro + chapter notes), Urdu bab titles.
# usage: python3 tools/addbook/muslim_alawi/build2.py <json>   (run align.py and build.py first; re-runnable only on a tree produced by build.py)
import json,re,sys,os,glob,hashlib,unicodedata
sys.path.insert(0,'tools/addbook/tazkira3')
from common import quotes,sayyidna
SRC=sys.argv[1];KEY='muslim'
d=json.load(open(SRC,encoding='utf-8'))
res={int(k):v for k,v in json.load(open('/tmp/mal_align.json')).items()}
res.pop(24,None);res[19]=[7,1.0]   # site row 7 holds narrations [8]-[14] glued together; Alawi [8] is its first
res.pop(12,None);res[13]=[1,1.0]   # row 1 is Alawi [2] (Ali), Alawi [1] is not in the Turkish edition
res.pop(87,None);res[27]=[9,1.0]   # site row 9 holds the whole chapter of the weak narrators (about 75 narrations) glued together; Alawi [16] is its first
B2A={v[0]:k for k,v in res.items()}
DG=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
def clean(t):
    t=t.replace('((','«').replace('))','»');t=quotes(t);t=sayyidna(t)
    return re.sub(r'[ \t]+',' ',t).strip()
exec(open('tools/addbook/muslim_alawi/build.py').read().split('A={}')[0].split('def sharh')[1].join(['def sharh','']) if False else '')
# reuse sharh() from build.py
src=open('tools/addbook/muslim_alawi/build.py',encoding='utf-8').read()
i=src.index('DOT=');j=src.index('A={}')
ns={'re':re,'quotes':quotes,'sayyidna':sayyidna}
exec(src[i:j].replace('def clean(t):','def _c(t):'),ns);ns['clean']=clean
sharh=ns['sharh']
def load(lang):
    rows=[]
    for fn in sorted(glob.glob('coll/%s_%s_*.js'%(KEY,lang)),key=lambda p:int(re.search(r'_%s_(\d+)_'%lang,p).group(1))):
        s=open(fn,encoding='utf-8').read();rows+=json.loads(s[s.index(',[[')+1:s.rindex(')')])
    return rows
REG=json.loads((lambda s:s[s.index('COLLS(')+6:s.rindex(')')])(open('coll/index.js',encoding='utf8').read()))
E=[e for e in REG if e['key']==KEY][0]
assert E['count']==7610,E['count']

ur=load('ur');ar=load('ar')
# row 7: keep only the first narration, with Alawi [8] as its second translation (the rest are separate rows below)
cut=ar[6][1].index('بِمِثْلِ ذَلِكَ')+len('بِمِثْلِ ذَلِكَ');assert 'يَحْيَى بْنُ يَحْيَى' in ar[6][1][cut:cut+60];assert ar[6][0]==7
ar[6]=[7,ar[6][1][:cut].strip()+' .']+ar[6][2:]
x=d[19];ex={'u2':clean(x['urdu'])};f=sharh(x['sharh']);t=x['takhreej'].strip()
if f:ex['f2']=f
if t:ex['k']=t
ur[6]=ur[6][:3]+[ex];assert ur[6][0]==7
x=d[13];ex={'u2':clean(x['urdu'])};f=sharh(x['sharh']);t=x['takhreej'].strip()
if f:ex['f2']=f
if t:ex['k']=t
assert ur[0][0]==1;ur[0]=ur[0][:3]+[ex]
# row 9 holds [16]...[92] glued; it keeps its first narration, the rest are separate rows below
def wordsof(t):
    out=[]
    for m in re.finditer(r'[\u0621-\u0652\u0670]+',t):
        w=re.sub('[\u064b-\u065f\u0670\u0640]','',m.group(0)).translate(str.maketrans('أإآىةؤئ','ااايهوي'))
        if w:out.append((w,m.start()))
    return out
def cut_first(row,nxt):
    hw=wordsof(row[1]);nw=[w for w,_ in wordsof(d[nxt]['arabic'])][:3]
    for k in range(3,len(hw)-2):
        if [w for w,_ in hw[k:k+3]]==nw:return [row[0],row[1][:hw[k][1]].strip()]+row[2:]
    raise SystemExit('cut point not found for row %d'%row[0])
assert ar[0][0]==1 and ar[8][0]==9
ar[8]=cut_first(ar[8],28)
print('row9',len(ar[8][1]))
x=d[27];ex={'u2':clean(x['urdu']),'only2':1};f=sharh(x['sharh']);t=x['takhreej'].strip()
if f:ex['f2']=f
if t:ex['k']=t
k9=[i for i,r in enumerate(ur) if r[0]==9]
if k9:ur[k9[0]]=ur[k9[0]][:3]+[ex]
else:
    pos=[i for i,r in enumerate(ur) if r[0]>9][0];ur.insert(pos,[9,ex['u2'],'',ex])
# ---- 1. missing muqaddima hadith
miss=[i for i in range(12,104) if i not in res]
print('missing muqaddima',len(miss))
NID=E['count']+1;newar=[];newur=[];runs=[];babs={};prev=None
def babparts(x):
    L=[l.strip() for l in x['bab'].split('\n') if l.strip()]
    a=re.sub(r'^[\d۰-۹]+[\s.·…]*','',L[0]) if L else ''
    u=L[1] if len(L)>1 else ''
    return a,u
for k,i in enumerate(miss):
    x=d[i];nid=NID+k
    newar.append([nid,x['arabic'].replace('((','«').replace('))','»').strip()])
    ex={}
    ex['only2']=1
    f=sharh(x['sharh']);t=x['takhreej'].strip()
    if f:ex['f2']=f
    if t:ex['k']=t
    ua=clean(x['urdu'])
    a,u=babparts(x)
    if a and a!=prev:
        babs[nid]=a;prev=a
        if u:ex['t']=u
    newur.append([nid,ua,'',dict(ex,u2=ua)])
    m=re.match(r'\[([\d۰-۹]+)\]',x['number']);runs.append([nid,int(m.group(1).translate(DG)),1])
# ---- 2. Urdu bab titles
def norm(t):
    t=unicodedata.normalize('NFKD',t);t=re.sub('[\u064b-\u065f\u0670\u0640]','',t)
    t=t.translate(str.maketrans('أإآىةؤئ','ااايهوي'));return set(re.findall('[\u0621-\u064a]+',t))-{'باب'}
def urt(x):
    L=[l.strip() for l in x['bab'].split('\n') if l.strip()]
    if len(L)<2:return None,None
    u=re.sub(r'^(باب)\s*[\d۰-۹]+\s*[:：]?\s*',r'\1: ',clean(L[1]));u=re.sub(r'^باب:\s*باب\b','باب',u)
    return re.sub(r'^[\d۰-۹]+[\s.·…]*','',L[0]),u
bab={int(k):v for k,v in E['bab'].items()}
starts=sorted(bab);T={};strong=weak=lowl=0;lows=[]
for a,sid in enumerate(starts):
    if sid in B2A and d[B2A[sid]]['bab'].strip():
        ar_,u=urt(d[B2A[sid]])
        if u:T[sid]=u;strong+=1;continue
    end=starts[a+1] if a+1<len(starts) else 10**9
    c=[B2A[i] for i in range(sid,min(end,sid+40)) if i in B2A]
    if not c:lowl+=1;lows.append((sid,'nomatch'));continue
    h=c[0]
    while h>12 and not d[h]['bab'].strip():h-=1
    ar_,u=urt(d[h])
    if not u:lowl+=1;continue
    A=norm(ar_);S=norm(bab[sid]);j=len(A&S)/max(1,len(A|S))
    if j>=0.5:T[sid]=u;weak+=1
    else:lowl+=1;lows.append((sid,round(j,2),ar_[:40],bab[sid][:40]))
print('bab titles strong',strong,'sim',weak,'left out',lowl)
json.dump(lows,open('/tmp/muslim_bab_low.json','w'),ensure_ascii=False)
for r in ur:
    if r[0] in T:
        ex=dict(r[3]) if len(r)>3 else {};ex['t']=T[r[0]]
        del r[3:];r.append(ex)
ur+=newur;ar+=newar
# ---- write data files
def write(lang,rows,maxc):
    for f in os.listdir('coll'):
        if f.startswith('%s_%s_'%(KEY,lang)):os.remove('coll/'+f)
    files=[];cur=[];size=0
    def flush():
        nonlocal cur,size
        if not cur:return
        body='COLLDATA("%s","%s",%s)'%(KEY,lang,json.dumps(cur,ensure_ascii=False,separators=(',',':')))
        h=hashlib.md5(body.encode()).hexdigest();name='%s_%s_%d_%s.js'%(KEY,lang,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf8').write(body)
        files.append([cur[0][0],cur[-1][0],name,len(body.encode()),h[:10]]);cur=[];size=0
    for r in rows:
        cur.append(r);size+=len(r[1])+(len(json.dumps(r[3],ensure_ascii=False)) if len(r)>3 else 0)
        if size>maxc:flush()
    flush();return files
fu=write('ur',ur,90000)
# ar: file 1 is rewritten only for row 7, file 2 untouched, add a third one
a1=E['files']['ar'][0];t1=open('coll/'+a1[2],encoding='utf-8').read();rows1=json.loads(t1[t1.index(',[[')+1:t1.rindex(')')])
rows1[6]=ar[6];rows1[8]=ar[8];b1='COLLDATA("%s","ar",%s)'%(KEY,json.dumps(rows1,ensure_ascii=False,separators=(',',':')))
h1=hashlib.md5(b1.encode()).hexdigest();n1='%s_ar_1_%s.js'%(KEY,h1[:6]);os.remove('coll/'+a1[2]);open('coll/'+n1,'w',encoding='utf8').write(b1);old1=a1[2];a1[2]=n1
for f in glob.glob('coll/%s_ar_3_*'%KEY):os.remove(f)
body='COLLDATA("%s","ar",%s)'%(KEY,json.dumps(newar,ensure_ascii=False,separators=(',',':')))
h=hashlib.md5(body.encode()).hexdigest();an='%s_ar_3_%s.js'%(KEY,h[:6]);open('coll/'+an,'w',encoding='utf8').write(body)
E['files']['ar']=[x for x in E['files']['ar'] if '_ar_3_' not in x[2]]+[[newar[0][0],newar[-1][0],an]]
E['files']['ur']=[[a,b,n] for a,b,n,_,_ in fu]
E['count']=newar[-1][0]
E['bab'].update({str(k):v for k,v in babs.items()})
E['an']['_r']=[r for r in E['an']['_r'] if r[0]<7611]+runs
E['sections']=[s for s in E['sections'] if s[0]!=56]
E['sections'].insert(1,[56,'بقية أحاديث المقدمة',newar[0][0],newar[-1][0]])
E['secL']['ur']=E['secL']['ur'][:55]+['مقدمہ کی بقیہ احادیث']
# ---- 3. front pieces
def paras(t,heads=False):
    out=[]
    for ln in t.split('\n'):
        ln=clean(ln)
        if not ln:continue
        if heads and len(ln)<=30 and ln.endswith(':'):ln='§'+ln[:-1].strip()
        out.append(ln)
    return out
F=lambda i,h=False:paras(d[i]['text'],h)
intro=[['عرض ناشر',F(0)],['عرض مترجم',F(1)],['تقریظ',F(2)],['اصطلاحات حدیث',F(3,True)+F(4,True)],
       ['سیرت امام مسلم رحمہ اللہ',F(5)+F(8)],['مقدمہ',F(6)+F(7)],['مقدمۃ الکتاب (امام مسلم رحمہ اللہ)',F(9)+F(10)+F(11)+F(104)]]
E['intro']=intro;E['introUrOnly']=True
def kit(i):
    L=paras(d[i]['text']);return [l for l in L if l not in('۱','۴۶') and not re.fullmatch(r'كِتَابُ [\u0600-\u06ff ]+',l) and l!='ایمان کا بیان']
sahaba=[s for s in E['sections'] if 'الصحابة' in s[1] or 'الصحابة' in unicodedata.normalize('NFC',s[1])]
print('sahaba sec',sahaba)
nt={'2':['§کتاب الایمان کا تعارف']+kit(105),str(sahaba[0][0]):['§کتاب فضائل الصحابہ کا تعارف']+paras(d[6182]['text'])}
for f in glob.glob('coll/%s_nt_*'%KEY):os.remove(f)
body='COLLNT("%s",%s)'%(KEY,json.dumps(nt,ensure_ascii=False,separators=(',',':')))
h=hashlib.md5(body.encode()).hexdigest();nn='%s_nt_1_%s.js'%(KEY,h[:6]);open('coll/'+nn,'w',encoding='utf8').write(body)
E['ntx']=[[1,60,nn]];E['ntxUrOnly']=True
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json'));g=[x for x in o['groups'] if x['id']=='c_'+KEY][0]
g['f']=[x for x in g['f'] if '_ur_' not in x[0] and old1 not in x[0] and '_ar_3_' not in x[0] and '_nt_' not in x[0]]
for a,b,n,sz,hh in fu:g['f'].append(['coll/'+n,hh,'coll/'+n,sz])
for n in(an,nn,n1):
    bb=open('coll/'+n,'rb').read();g['f'].append(['coll/'+n,hashlib.md5(bb).hexdigest()[:10],'coll/'+n,len(bb)])
g['b']=sum(x[3] for x in g['f'])
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
print('done',len(newar),'new rows; intro size',sum(len(p) for _,ps in intro for p in ps))
