#!/usr/bin/env python3
"""sh133 (Al-Ahadith al-waridah fi fada'il as-sahaba, Su'ud al-Sa'idi): (1) the library rows were built from the EPUB page files in
ALPHABETICAL file order (volumes 10, 11, 12 first, then 1..9): rows 1..2852 (vols 10-12) are moved behind row 12735 (old ids -> new ids,
word index, sections, registry rewritten); (2) footnotes (hawashi) of the EPUB are attached to the rows that hold their marks «(١)» as ext {fn:"(١) …\n…"}
(marks matched by number + the letters before the mark, sequential); new sections for the 4 headings that sat inside the old section 1.
usage: python3 tools/addbook/fn133/build.py <epub-extract-dir> [--write]   then tools/pages/build.py 133, tools/rehash.py, bump sw.js"""
import sys,re,glob,html,json,os,hashlib,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/pages')
from align import N,rows
D=sys.argv[1];W='--write' in sys.argv;KEY='sh133';K=2852
fs=sorted(glob.glob(D+'/OEBPS/text/*.xhtml'),key=lambda f:tuple(map(int,re.search(r'page_(\d+)_(\d+)',f).groups())))
GB='';E=[];NT={}
for pi,f in enumerate(fs):
    t=open(f,encoding='utf8').read();b=t[t.find('<body'):];body='';nt={}
    for a,c in re.findall(r'<p([^>]*)>(.*?)</p>',b,re.S):
        x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',c))).strip()
        if 'hamesh' in a:
            for p in re.split(r'(?=\(\^[٠-٩]+\))',x):
                m=re.match(r'\(\^([٠-٩]+)\)\s*(.*)',p,re.S)
                if m: nt[m.group(1)]=(nt.get(m.group(1),'')+' '+m.group(2)).strip()
        elif 'text-center' not in a: body+=x+' '
    for m in re.finditer(r'\(\^([٠-٩]+)\)',body): E.append((pi,m.group(1),(GB[-30:]+N(body[:m.start()]))[-30:]))
    GB+=N(body);NT[pi]=nt
DBG='--dbg' in sys.argv
IX=collections.defaultdict(list)
for j_,e_ in enumerate(E): IX[(e_[1],e_[2])].append(j_)
old=list(rows(KEY));assert len(old)==12735
order=list(range(K,len(old)))+list(range(0,K));old2new={order[i]+1:i+1 for i in range(len(order))}
R=[[i+1,old[o][1]] for i,o in enumerate(order)]
out={};cur=0;miss=0;tot=0;prev=''
for r in R:
    tx=r[1];fn=[]
    for m in re.finditer(r'\(([٠-٩]{1,2})\)',tx):
        tot+=1;num=m.group(1);ctx=(prev[-30:]+N(tx[:m.start()]))[-30:];hit=None
        for j in IX.get((num,ctx),[]):
            if cur<=j<cur+60: hit=j;break
        if hit is None:
            for j in range(cur,min(len(E),cur+3)):
                if E[j][1]==num and E[j][2][-12:]==ctx[-12:]: hit=j;break
        if hit is None:
            miss+=1
            if miss<6: print("MISS",r[0],num,ctx,cur,E[cur][:3] if cur<len(E) else None)
            continue
        if hit-cur>3 and DBG: print('JUMP',r[0],num,hit-cur,E[hit][:3])
        cur=hit+1;nt=NT[E[hit][0]].get(num)
        if nt: fn.append('(%s) %s'%(num,nt))
    prev=N(tx)
    if fn: out[r[0]]=fn
print('site marks',tot,'unmatched',miss,'rows with notes',len(out),'notes',sum(len(v) for v in out.values()),'epub marks',len(E),'consumed',cur)
if not W: sys.exit()
for r in R:
    if r[0] in out: r+= ['',{'fn':'\n'.join(out[r[0]])}]
idx=open('coll/index.js',encoding='utf8').read();REG=json.loads(idx[idx.index('(')+1:idx.rindex(')')]);B=[x for x in REG if x['key']==KEY][0]
o=json.load(open('offline.json',encoding='utf8'));g=[g for g in o['groups'] if g['id']=='c_'+KEY][0]
for a,z,name in B['files']['ar']: os.remove('coll/'+name)
files=[];cur_=[];size=0
def flush():
    global cur_,size
    if not cur_:return
    body='COLLDATA("%s","ar",%s)'%(KEY,json.dumps(cur_,ensure_ascii=False,separators=(',',':')));h=hashlib.md5(body.encode()).hexdigest()
    name='%s_ar_%d_%s.js'%(KEY,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf8').write(body);files.append([cur_[0][0],cur_[-1][0],name,len(body.encode()),h[:10]]);cur_=[];size=0
for r in R:
    cur_.append(r);size+=len(r[1])
    if size>180000:flush()
flush()
# sections: old 2..92 shifted; old section 1 (rows 1..2872) = rows 2853..2872 (cover) + vols 10-12
S=B['sections'];sh=lambda x:x-K
def heading_row(pat,lo,hi):
    for i in range(lo,hi):
        if re.match(pat,old[i][1].strip()) : return old2new[i+1]
new=[[1,'غلاف الجزء الأول',1,old2new[2873]-1]]
for s in S[1:]: new.append([len(new)+1,s[1],old2new[s[2]],old2new[s[3]] if s[3]<=2852 or True else 0])
# the last old section (92) runs on through vol 10-11 up to the «الفصل الثالث» heading
h3=heading_row(r'^الفصل الثالث الأحاديث الواردة في فضائل الصحابيات',0,2852);h4=heading_row(r'^الفصل الرابع الأحاديث',0,2852);hk=heading_row(r'^الخاتمة$',0,2852);hf=old2new[1834]
new[-1][3]=h3-1
new+= [[len(new)+1,'الفصل الثالث الأحاديث الواردة في فضائل الصحابيات',h3,h4-1],[len(new)+2,'الفصل الرابع الأحاديث الواردة في فضائل البنات اللائي ولدن في عهد النبي ﷺ',h4,hk-1],[len(new)+3,'الخاتمة',hk,hf-1],[len(new)+4,'الفهارس',hf,12735]]
for k in range(len(new)-1): assert new[k][3]+1==new[k+1][2],(new[k],new[k+1])
assert new[0][2]==1 and new[-1][3]==12735
B['sections']=new;B['files']={'ar':[[a,b_,n] for a,b_,n,_,_ in files]};B['count']=12735
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
keep=[f for f in g['f'] if '/pg/' in f[0]]
g['f']=[['coll/'+n,h,'coll/'+n,sz] for a,b_,n,sz,h in files]+keep;g['b']=sum(f[3] for f in g['f'])
json.dump(o,open('offline.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
# word index: row ids of this book
def b36(n):
    d='0123456789abcdefghijklmnopqrstuvwxyz'
    if n==0: return '0'
    s=''
    while n: s=d[n%36]+s;n//=36
    return s
def enc(ns):
    out_=[];p=0
    for n in ns: out_.append(b36(n-p));p=n
    return ','.join(out_)
def dec(l):
    p=0;ns=[]
    for x in l.split(','):
        if x[0]=='~': raise Exception('fractional')
        p+=int(x,36);ns.append(p)
    return ns
tot=0
for bidx in range(512):
    p='coll/ix/%d.js'%bidx;s=open(p,encoding='utf8').read()
    m=re.match(r'(SIDX\(\d+,)(\{.*\})(,\[.*\]\);?\s*)$',s,re.S);d=json.loads(m.group(2));books=json.loads(m.group(3)[1:].rstrip(');\n '));bk=b36(books.index(KEY));ch=0
    for w,v in list(d.items()):
        if not v: continue
        parts=v.split(';');outp=[]
        for part in parts:
            b_,l=part.split(':',1)
            if b_==bk: outp.append(bk+':'+enc(sorted(set(old2new[x] for x in dec(l)))));ch+=1
            else: outp.append(part)
        d[w]=';'.join(outp)
    if ch: open(p,'w',encoding='utf8').write(m.group(1)+json.dumps(d,ensure_ascii=False,separators=(',',':'))+m.group(3));tot+=ch
print('index entries rewritten',tot,'files',len(files))
