# six «N-1» ahadith become full rows right after their parents in `fazail` (owner 23-12-2026); every later row id shifts,
# printed numbers (registry `an`) of old rows stay as they were. Run on the ORIGINAL (743-row) data only.
import json,re,glob,sys,subprocess
BASE='fb70871bc'
TK={'10345':'صحيح:|رواه ابن سعد في الطبقات (3/507)، وأبو يعلى (3413)، وابن حبان (7184)، والحاكم (3/353).','10346':'صحيح:|رواه البخاري (7105، 7106، 7107).','10388':'صحيح:|رواه البخاري (3753).','10392':'صحيح:|رواه البخاري (7100).','10398':'صحيح:|رواه ابن ماجه (3324).','10403':'حسن:|رواه الترمذي (3888)، والطبراني في الكبير (23/40).'}
TKS={n:'\ue000'+v.split('|')[0]+'\ue001 '+v.split('|')[1] for n,v in TK.items()}
P=[(542,'10345'),(543,'10346'),(585,'10388'),(589,'10392'),(595,'10398'),(600,'10403')]
PID=[p for p,_ in P]
NP={542:3,543:1,585:1,589:1,595:1,600:1}
f=lambda i:i+sum(1 for q in PID if q<i)
new=lambda p:f(p)+1
FN={'ar':'coll/fazail_ar_1_2dc288.js','ur':'coll/fazail_ur_1_0f0c3a.js','en':'coll/fazail_en_1_71afd3.js','bn':'coll/fazail_bn_1_c7d17a.js'}
lines=[l.strip() for l in open(sys.argv[1],encoding='utf8') if l.strip() and not set(l.strip())<=set('-')]
UR=dict(zip([n for _,n in P],lines[-6:]))
sub={};en={}
for fl in glob.glob('data/h/*.js'):
    t=open(fl,encoding='utf8').read()
    for _,n in P:
        ad=''.join(chr(0x660+int(c)) for c in n)
        m=re.search(r'"%s-١ — ([^"]*)"((?:,"[^"]*")*?)\],"takhrij"'%ad,t)
        if m: sub[n]=(m.group(1),[re.sub('[\ue000\ue001]','',x) for x in re.findall(r'"([^"]*)"',m.group(2))])
        m=re.search(r'"%s-1 — ([^"]*)"'%n,t)
        if m: en[n]=m.group(1)
def orig(path): return subprocess.check_output(['git','show',BASE+':'+path]).decode('utf8')
def parse(t):
    i=t.index('",[[')+2;j=t.rindex(']')+1;return t[:i],json.loads(t[i:j]),t[j:]
for lang,path in FN.items():
    h,rows,tl=parse(orig(path));assert max(r[0] for r in rows)==743 and len(rows)==743
    out=[]
    for r in rows:
        i=r[0]
        if lang=='ur' and i in NP: r[1]='\n'.join(r[1].split('\n')[:NP[i]])
        out.append([f(i)]+r[1:])
        if i in PID:
            n=dict(P)[i];a,tk=sub[n]
            txt={'ar':'\n'.join([a]+tk[:-1]),'ur':UR[n],'en':en.get(n,''),'bn':''}[lang]
            out.append([new(i),txt]+([TKS[n]] if lang=='ur' else []))
    assert [r[0] for r in out]==list(range(1,750))
    open(path,'w',encoding='utf8').write(h+json.dumps(out,ensure_ascii=False,separators=(',',':'))+tl)
# registry
s=open('coll/index.js',encoding='utf8').read();i0=s.index('(')+1;j0=s.rindex(')')
reg=json.loads(s[i0:j0]);b=[x for x in reg if x['key']=='fazail'][0]
o=json.loads(orig('coll/index.js')[orig('coll/index.js').index('(')+1:orig('coll/index.js').rindex(')')]);ob=[x for x in o if x['key']=='fazail'][0]
for k in ('sections','jami','an','files','count'): b[k]=ob[k]
disp={}
for a,v,c in ob['an']['_r']:
    for k in range(c): disp[a+k]=v+k
for i in range(1,744): disp.setdefault(i,i)
b['sections']=[[x[0],x[1],f(x[2]),(new(x[3]) if x[3] in PID else f(x[3]))]+x[4:] for x in ob['sections']]
b['jami']={}
for k,v in ob['jami'].items(): b['jami'][str(f(int(k)))]=v
for p,n in P: b['jami'][str(new(p))]=n+'-1'
runs=[];cur=None
for i in range(1,744):
    j=f(i);v=int(disp[i]) if str(disp[i]).isdigit() else None
    if cur and v is not None and j==cur[0]+cur[2] and v==cur[1]+cur[2]: cur[2]+=1
    else:
        if cur: runs.append(cur)
        cur=[j,v,1]
runs.append(cur)
b['an']={'_r':runs}
for p,n in P: b['an'][str(new(p))]=str(disp[p])+'-1'
b['count']=749
b['files']={l:[[1,749,v[0][2]]] for l,v in ob['files'].items()}
# siyar pointer sections src:fazail
for x in reg:
    for sec in x.get('sections',[]) if x['key']!='fazail' else []:
        if len(sec)>5 and isinstance(sec[5],dict) and sec[5].get('src')=='fazail':
            sec[2]=f(sec[2]);sec[3]=f(sec[3])
open('coll/index.js','w',encoding='utf8').write(s[:i0]+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+s[j0:])
# daily content links
for fl in glob.glob('dc/ur_*.js'):
    t=open(fl,encoding='utf8').read()
    t2=re.sub(r's/fazail/n/(\d+)',lambda m:'s/fazail/n/%d'%f(int(m.group(1))),t)
    if t2!=t: open(fl,'w',encoding='utf8').write(t2)
# Arabic word index
bi=None
for fl in glob.glob('coll/ix/*.js'):
    t=open(fl,encoding='utf8').read()
    m=re.match(r'SIDX\((\d+),(\{.*\}),(\[.*\])\);?\s*$',t,re.S)
    books=json.loads(m.group(3));
    if 'fazail' not in books: continue
    bi=books.index('fazail');bk=format(bi,'x') if False else None
    d=json.loads(m.group(2));key=str(bi) ;ch=False
    def b36(n):
        a='0123456789abcdefghijklmnopqrstuvwxyz'
        if n==0: return '0'
        r=''
        while n: r=a[n%36]+r;n//=36
        return r
    for w,v in d.items():
        if not isinstance(v,str): continue
        parts=v.split(';');np=[]
        for pt in parts:
            bb,lst=pt.split(':',1)
            if int(bb,36)==bi:
                prev=0;ids=[];
                for tkn in lst.split(','):
                    if tkn[0]=='~': ids.append(float(tkn[1:]))
                    else: prev+=int(tkn,36);ids.append(prev)
                ids=[f(x) if isinstance(x,int) else x for x in ids]
                prev=0;o2=[]
                for x in ids:
                    if isinstance(x,float): o2.append('~'+repr(x))
                    else: o2.append(b36(x-prev));prev=x
                pt=bb+':'+','.join(o2);ch=True
            np.append(pt)
        d[w]=';'.join(np)
    open(fl,'w',encoding='utf8').write('SIDX(%s,%s,%s);'%(m.group(1),json.dumps(d,ensure_ascii=False,separators=(',',':')),m.group(3)))
print('done')
