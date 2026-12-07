#!/usr/bin/env python3
"""Raheeq al-Makhtum (Urdu): word-level patch of the site rows from the owner's corrected JSON (owner 07-12-2026).
Per section: old tokens (rows of the section, lines starting with § skipped) are aligned with the JSON tokens of the same section.
Small «replace» spans take the JSON words; missing sentences («insert») are added; nothing else (marks, verses, سیدنا, notes) is touched.
usage: python3 tools/addbook/raheeq/patch.py <Ar-Raheeq_Al-Makhtum_Corrected.json> [--dry]"""
import json,re,sys,os,glob,hashlib,difflib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
def tidy(t):
    t=re.sub(r'(\S) ([،۔؛])(?=\S)',lambda m:m.group(1)+m.group(2)+' ',t)
    L=t.split('\n');out=[]
    for p in L:
        if out and not out[-1].startswith('§') and len(out[-1])>60 and not p.startswith('§') and not re.search(r'[۔؟!:»’‘”\]\)".﴾؛ً-ْ]\s*$',out[-1]) and not re.search(r'\(\d+\)\s*$',out[-1]) and re.match(r'[ء-ۓ]',p) and not re.search(r'[ً-ْ]',p.split()[0]) and not re.search(r'[ً-ْ]',out[-1].split()[-1]):
            out[-1]=out[-1]+' '+p
        else: out.append(p)
    def split(p):
        if p.startswith('§') or len(p)<=1400: return [p]
        mid=len(p)//2;best=None
        for m in re.finditer(r'۔ (?=[^\s])',p):
            a=m.end();h=p[:a]
            if h.count('’’')!=h.count('‘‘') or h.count('﴿')!=h.count('﴾') or h.count('(')!=h.count(')') or h.count('«')!=h.count('»'): continue
            if best is None or abs(a-mid)<abs(best-mid): best=a
        if best is None: return [p]
        return split(p[:best].rstrip())+split(p[best:])
    res=[]
    for p in out: res+=split(p)
    return '\n'.join(res)
src=sys.argv[1];DRY='--dry' in sys.argv
d=json.load(open(src,encoding='utf8'))
def node_text(s):
    t=[s.get('text','')]
    for x in s.get('subsections',[]) or []: t.append(node_text(x))
    return '\n'.join(t)
J=[node_text(s) for s in d['sections']]
KEY='raheeq'
s=open('coll/index.js',encoding='utf8').read()
A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
E=[x for x in A if x['key']==KEY][0]
rows={}
for f in E['files']['ur']:
    t=open('coll/'+f[2],encoding='utf8').read()
    for r in json.loads(t[t.index(',[[')+1:t.rindex(')')]): rows[r[0]]=r
HAR=re.compile('[ً-ٰٟۖ-ۭـ‌‍⁠]')
MAP=str.maketrans({'ٱ':'ا','أ':'ا','إ':'ا','آ':'ا','ي':'ی','ى':'ی','ك':'ک','ه':'ہ','ۃ':'ہ','ة':'ہ','ے':'ی','ۓ':'ی','ں':'ن','ؤ':'و','ئ':'ی','ۂ':'ہ'})
def norm(w):
    if re.fullmatch(r'[\(\[][^\)\]]*[\)\]][۔،:؛.]*',w) and re.search(r'[0-9\u06f0-\u06f9]',w): return ''
    w=HAR.sub('',w).translate(MAP)
    w=re.sub(r'[^ء-يٮ-ۓa-zA-Z0-9۰-۹]','',w)
    if w in ('حضرت','سیدنا','سیدہ'): return 'X'
    return w
def quotes(w):
    w=w.replace('{','').replace('}','')
    w=re.sub(r"^(''|\"|“|”)+","’’",w);w=re.sub(r"(''|\"|“|”)+$","‘‘",w);return w
total=0;chg=0;ins=0
SN=set();SH=set()
for r in rows.values():
    SN.update(re.findall(r'سیدنا (\S+)',r[1]));SH.update(re.findall(r'سیدہ (\S+)',r[1]))
def sayy(ws):
    ws=list(ws)
    for i,w in enumerate(ws[:-1]):
        if w=='حضرت':
            n=re.sub(r'[۔،:؛]+$','',ws[i+1])
            if n in SH: ws[i]='سیدہ'
            elif n in SN: ws[i]='سیدنا'
    return ws
newrows={k:list(v) for k,v in rows.items()}
for si,(sec) in enumerate(E['sections']):
    a,b=sec[2],sec[3]
    toks=[]  # (row, start, end, text)
    for k in range(a,b+1):
        t=rows[k][1];pos=0
        for line in t.split('\n'):
            if not line.startswith('§'):
                for m in re.finditer(r'\S+',line): toks.append((k,pos+m.start(),pos+m.end(),m.group()))
            pos+=len(line)+1
    jt=J[si].split()
    on=[norm(x[3]) for x in toks];jn=[norm(x) for x in jt]
    frozen=set();inv=False;inref=False
    for i,x in enumerate(toks):
        w=x[3]
        if '﴿' in w: inv=True
        if inv: frozen.add(i)
        if '﴾' in w: inv=False;inref=True;continue
        if inref and not inv:
            if w.startswith('[') or inref=='c':
                frozen.add(i)
                if ']' in w: inref=False
                else: inref='c'
            else: inref=False
    def arab(w): return len(re.findall('[\u064b-\u065f\u0670]',w))>=2 or bool(re.search('[يكةىأإ]',w))
    for i,x in enumerate(toks):
        if arab(x[3]): frozen.add(i)
    for i in frozen: on[i]=''
    JA=[arab(w) for w in jt]
    jn=[('' if JA[i] else x) for i,x in enumerate(jn)]
    # drop empty-normalised tokens (marks, punctuation only) from the comparison
    oi=[i for i,x in enumerate(on) if x];ji=[i for i,x in enumerate(jn) if x]
    A_=[on[i] for i in oi];B_=[jn[i] for i in ji]
    sm=difflib.SequenceMatcher(None,A_,B_,autojunk=False)
    edits=[]
    ops=[o for o in sm.get_opcodes()]
    groups=[];cur=None
    for o in ops:
        if o[0]=='equal':
            if cur is not None and (o[2]-o[1])<=2 and o is not ops[-1]: cur[1].append(o)
            else:
                if cur is not None: groups.append(cur);cur=None
            continue
        if cur is None: cur=[o,[o]]
        else: cur[1].append(o)
    if cur is not None: groups.append(cur)
    for first,g in groups:
        ns=[o for o in g if o[0]!='equal'];i1=ns[0][1];i2=ns[-1][2];j1=ns[0][3];j2=ns[-1][4]
        # trailing equal gap ops inside g are kept inside the span
        i2=g[-1][2] if g[-1][0]=='equal' and False else i2
        if (i2-i1)>30 and not (i2==i1) : continue
        if (j2-j1)>120: continue
        newraw=[jt[ji[j]] for j in range(j1,j2)]
        bad=lambda w: bool(re.search(r'["\'“”‘’«»\[\]()<>:/a-zA-Z]',w))
        if any(bad(w) for w in newraw): continue
        if i2>i1 and ((i2-i1)>8 or (j2-j1)>8): continue
        if i2==i1 and (j2-j1)>60: continue
        new=[quotes(w) for w in newraw]
        if i2>i1:
            if i1>=len(oi) or i2-1>=len(oi): continue
            o0=oi[i1];o1=oi[i2-1]
            if toks[o0][0]!=toks[o1][0]: continue
            if not new: continue
            if any(i in frozen for i in range(o0,o1+1)): continue
            if any(re.search(r'\(\d+\)(?!$)',toks[i][3]) for i in range(o0,o1+1)): continue
            LW=r'[\u0621-\u064a\u066e-\u06d3a-zA-Z0-9\u06f0-\u06f9]'
            f0=toks[o0][3];l0=toks[o1][3]
            lead=re.match(r'^[^\w\u0600-\u06ff]*',f0).group()
            mt=re.search(r'[^\w\u0600-\u06ff]*$',l0);trail=mt.group() if mt else ''
            nf=re.sub(r'^[^\w\u0600-\u06ff]+','',new[0]);nl=new[-1]
            tm=re.search(r'[^\w\u0600-\u06ff]*$',nl);ntr=tm.group() if tm else ''
            core_last=nl[:len(nl)-len(ntr)] if ntr else nl
            if len(new)==1: nf=re.sub(r'^[^\w\u0600-\u06ff]+','',core_last) if core_last else nf
            else: new[0]=nf
            pun=''.join(c for c in ntr if c in '۔؟!:،؛.' and c not in trail)
            body=new[:-1]+[ (re.sub(r'^[^\w\u0600-\u06ff]+','',core_last) if len(new)>1 else nf) ]
            marks=[x[3] for x in toks[o0:o1+1] if re.fullmatch(r'\(\d+\)[۔،:؛.]*',x[3])]
            gm=re.search(r'(\(\d+\))[۔،:؛.]*$',l0)
            if gm and gm.group(1) not in ' '.join(marks): marks.append(gm.group(1))
            sy=[x[3] for x in toks[o0:o1+1] if x[3] in ('سیدنا','سیدہ')]
            hz=[i for i,w in enumerate(body) if w=='حضرت']
            if sy and len(sy)==len(hz):
                for i,w in zip(hz,sy): body[i]=w
            body=sayy(body)
            txt=lead+' '.join(body)+pun+trail.replace('(','') if False else lead+' '.join(body)+pun+re.sub(r'\(\d+\)$','',trail)
            if marks: txt+=' '+' '.join(marks)
            edits.append((toks[o0],toks[o1],txt));chg+=1
        elif j2>j1 and 0<i1<=len(oi):
            prev=toks[oi[i1-1]]
            edits.append((prev,prev,None,' '+' '.join(sayy(new))));ins+=1
    total+=len(edits)
    # apply per row from the end
    byrow={}
    for e in edits: byrow.setdefault(e[0][0],[]).append(e)
    for k,es in byrow.items():
        t=newrows[k][1]
        for e in sorted(es,key=lambda e:e[0][1],reverse=True):
            if e[2] is None: t=t[:e[0][2]]+e[3]+t[e[0][2]:]
            elif e[0][0]==e[1][0]: t=t[:e[0][1]]+e[2]+t[e[1][2]:]
        t=re.sub(r"(^|[\s(\[])''",lambda m:m.group(1)+'’’',t);t=t.replace("''",'‘‘');t=re.sub(r'\n{2,}','\n',t)
        newrows[k][1]=tidy(t)
print('sections',len(E['sections']),'edits',total,'replace',chg,'insert',ins)
if DRY: 
    json.dump({k:v[1] for k,v in newrows.items()},open('/tmp/raheeq_new.json','w'),ensure_ascii=False)
    sys.exit()
R=[newrows[k] for k in sorted(newrows)]
for f in glob.glob('coll/raheeq_ur_*'): os.remove(f)
files=[];cur=[]
def flush():
    global cur
    if not cur: return
    body='COLLDATA("raheeq","ur",%s)'%json.dumps(cur,ensure_ascii=False,separators=(',',':'))
    h=hashlib.md5(body.encode()).hexdigest()[:6];name='raheeq_ur_%d_%s.js'%(len(files)+1,h)
    open('coll/'+name,'w',encoding='utf8').write(body);files.append([cur[0][0],cur[-1][0],name,len(body.encode()),hashlib.md5(body.encode()).hexdigest()[:10]]);cur=[]
size=0
for r in R:
    cur.append(r);size+=len(r[1])
    if size>130000: flush();size=0
flush()
E['files']={'ur':[[a,b,n] for a,b,n,_,_ in files]}
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(A,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json'));g=[x for x in o['groups'] if x['id']=='c_'+KEY][0]
g['f']=[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in files];g['b']=sum(f[3] for f in files)
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
print('written',len(R),len(files))
