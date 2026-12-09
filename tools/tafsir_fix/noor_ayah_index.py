# Tafsir Noor al-Huda (owner 09-12-2026): index of the AYAH BLOCKS (a line that is only «﴿…﴾» followed by its translation line) -> (surah, first ayah, last ayah)
# so the reader can show them as a framed verse card and a surah/ayah search can jump to them. coll/ny/tafsirnoor_ay_<md5>.js = NOORAY({n:[ar names],e:[en names],d:{rowId:[[lineIdx,surah,a0,a1],..]}})
# lineIdx counts the NON-EMPTY lines of the row (the reader filters empty ones). Matching: Arabic 3-gram containment of the block in the ayahs a0.. (numbers in the text give a0/a1), surah chosen by text,
# then only the longest non-decreasing run of blocks is kept (blocks that quote a verse of another surah are not main ayah blocks). Unmatched/low blocks (basmala etc.) are left out.
import re,glob,json,collections,hashlib,os,bisect
rows=[]
for f in sorted(glob.glob('coll/tafsirnoor_ur_*.js'),key=lambda x:int(re.search(r'_ur_(\d+)_',x).group(1))):
    t=open(f,encoding='utf8').read();rows+=json.loads(t[t.index(',[[')+1:t.rindex(')')])
q=open('quran/ar_uthmani.js',encoding='utf8').read();Q=json.loads(q[q.index('["ar_uthmani",')+14:q.rindex(']')])
m=open('quran/meta.js',encoding='utf8').read();M=json.loads(m[m.index('(')+1:m.rindex(')')])['surahs']
cnt=[s[4] for s in M];assert len(Q)==sum(cnt)
HAR=re.compile('[ً-ٰٟۖ-ۭـ࣓-ࣿ]')
def norm(s):
    s=HAR.sub('',s)
    for a,b in (('ٱ','ا'),('ى','ي'),('ی','ي'),('ک','ك'),('ہ','ه'),('ۃ','ة'),('أ','ا'),('إ','ا'),('آ','ا'),('ؤ','و'),('ئ','ي'),('ء',''),('ٰ','')):s=s.replace(a,b)
    return re.sub(r'[^ء-ي]','',s)
def grams(x):return set(x[i:i+3] for i in range(len(x)-2))
G={};k=0
for si,c in enumerate(cnt):
    for a in range(c):G[(si+1,a+1)]=grams(norm(Q[k]));k+=1
D=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
ref=re.compile(r'^\s*\(.{1,60}\)\s*[۔.]?\s*$')
blocks=[]
for rid,tx in rows:
    L=[x for x in tx.split('\n') if x.strip()]
    for i,l in enumerate(L):
        mm=re.fullmatch(r'\s*﴿([^﴾]*)﴾\s*',l)
        if not mm or i+1>=len(L):continue
        if ref.match(L[i+1]):continue
        blocks.append((rid,i,mm.group(1)))
res=[];prev=1
for rid,i,t in blocks:
    ns=[int(x.translate(D)) for x in re.findall(r'۰۰([۰-۹]+)',t)]
    bg=grams(norm(re.sub(r'۰۰[۰-۹]+','',t)))
    if len(bg)<4:continue
    best=None
    for s in range(1,115):
        c=cnt[s-1]
        for a0 in ([ns[0]] if ns else range(1,c+1)):   # the number printed in the verse closes an ayah, so the first number is the first ayah of the block
            if a0<1 or a0>c:continue
            acc=set();a=a0;a1=a0
            while a<=c and a<a0+40:
                acc|=G[(s,a)];a1=a
                if len(bg&acc)/len(bg)>=.9 or (ns and a>=ns[-1]+1):break
                a+=1
            sc=len(bg&acc)/len(bg)
            key=(sc,-(abs(s-prev) if s>=prev else 1000+abs(s-prev)),-(a1-a0))
            if best is None or key>best[0]:best=(key,s,a0,a1)
    if best is None or best[0][0]<.6:continue
    res.append((rid,i,best[1],best[2],best[3]));prev=best[1]
# longest non-decreasing run by (surah, a0)
keys=[(r[2],r[3]) for r in res];tails=[];idxs=[];par=[-1]*len(keys)
for i,kv in enumerate(keys):
    p=bisect.bisect_right(tails,kv)
    if p==len(tails):tails.append(kv);idxs.append(i)
    else:tails[p]=kv;idxs[p]=i
    par[i]=idxs[p-1] if p else -1
keep=[];j=idxs[-1]
while j>=0:keep.append(j);j=par[j]
keep=sorted(keep);res=[res[i] for i in keep]
d=collections.OrderedDict()
# span = how many lines after the verse line belong to its translation (a page break can cut the translation in two paragraphs): go on while the line has no end
# (no «۔ ؟ ! ” ‘‘ )» and no ⟦n⟧ ayah mark) AND it ends in a word that cannot end a sentence (کے کی کا اور نہ …) or is far shorter than a translation of this verse; never into a verse/long commentary line
LR={rid:[x for x in tx.split('\n') if x.strip()] for rid,tx in rows}
DONE=re.compile(r'([۔؟!\.\?»”’‘"\)]|⟦\d+⟧)\s*$')
NOEND=set('کے کی کا کو کہ اور نہ سے میں پر تو ہی بھی ان اس جو یہ وہ پھر یا ہم تم کہ لیے لئے ساتھ بعد پہلے ہمیں انھیں انہیں اپنے اپنی اپنا ایک جب جس جن جنھیں'.split())
W=lambda x:len(re.sub(r'⟦\d+⟧','',x).split())
def span(L,i,nxt):
    aw=max(1,W(L[i]));k=i+1;tot=0
    if k>=len(L):return 0
    n=1;cur=W(L[k])
    while k<len(L) and k+1<nxt and n<4 and not DONE.search(L[k]):
        lw=re.sub(r'⟦\d+⟧','',L[k]).split()[-1] if L[k].split() else ''
        if not (lw in NOEND or cur/aw<1.3 or (re.search(r'⟦\d+⟧\s*$',L[k+1]) and W(L[k+1])<=0.6*cur)):break
        nl=L[k+1]
        if nl.startswith('﴿') or W(nl)>4*aw or cur+W(nl)>5*aw:break
        k+=1;n+=1;cur+=W(nl)
    return n-1
for rid,i,s,a0,a1 in res:d.setdefault(rid,[]).append([i,s,a0,max(a0,a1)])
for rid,l in d.items():
    st=sorted(x[0] for x in l)
    for x in l:
        nxt=min([y for y in st if y>x[0]]+[len(LR[rid])]);sp=span(LR[rid],x[0],nxt)
        if sp:x.append(sp)
body='NOORAY('+json.dumps({'n':[x[1] for x in M],'e':[x[0] for x in M],'d':d},ensure_ascii=False,separators=(',',':'))+')'
os.makedirs('coll/ny',exist_ok=True)
for f in os.listdir('coll/ny'):
    if f.startswith('tafsirnoor_ay_'):os.remove('coll/ny/'+f)
fn='tafsirnoor_ay_%s.js'%hashlib.md5(body.encode()).hexdigest()[:6];open('coll/ny/'+fn,'w',encoding='utf8').write(body)
idx=open('coll/index.js',encoding='utf8').read();j=json.loads(idx[idx.index('(')+1:idx.rindex(')')])
for x in j:
    if x['key']=='tafsirnoor':x['ay']=fn
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(j,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json',encoding='utf8'));g=[g for g in o['groups'] if g['id']=='c_tafsirnoor'][0]
g['f']=[f for f in g['f'] if '/ny/' not in f[0]];p='coll/ny/'+fn
g['f'].append([p,hashlib.md5(open(p,'rb').read()).hexdigest()[:10],p,os.path.getsize(p)])
g['b']=sum(f[3] for f in g['f'])
open('offline.json','w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
print('blocks',len(blocks),'kept',len(res),'surahs',len(set(r[2] for r in res)),'bytes',os.path.getsize(p))
