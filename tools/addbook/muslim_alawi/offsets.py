# For the 41 Turkish rows that hold several narrations: find where each Alawi narration starts inside the row's Arabic
# -> /tmp/mal_sg.json {row id: [[char offset, alawi index], ...]} (first = the row's own entry, offset 0)
import json,re,glob,unicodedata,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
al={int(k):v[0] for k,v in json.load(open('/tmp/mal_align.json')).items()}
att=json.load(open('/tmp/mal_attach.json'))['att']
rows={}
for fn in glob.glob('coll/muslim_ar_[12]_*.js'):
    s=open(fn,encoding='utf-8').read()
    for r in json.loads(s[s.index(',[[')+1:s.rindex(')')]):rows[r[0]]=r[1]
def norm(c):
    c=unicodedata.normalize('NFKD',c)
    return ''.join(x for x in c if not re.match('[\u064b-\u065f\u0670\u0640]',x)).translate(str.maketrans('أإآىةؤئ','ااايهوي'))
def words(t):
    out=[]
    for m in re.finditer('[\u0621-\u064a\u064b-\u065f\u0670]+',t):out.append((m.start(),norm(m.group())))
    return out
inv={v:k for k,v in al.items()}
out={};bad=[]
for h,lst in att.items():
    h=int(h);t=rows[h];W=words(t);ws=[w for _,w in W]
    own=[i for i,r in al.items() if r==h]
    ents=own+lst
    pos=[]
    for e in ents:
        ew=[w for _,w in words(d[e]['arabic'])][:14]
        best=None
        for n in (6,4,3):
            for k in range(0,9):
                key=ew[k:k+n]
                if len(key)<n:continue
                for i in range(len(ws)-n+1):
                    if ws[i:i+n]==key:best=W[max(0,i-k)][0];break
                if best is not None:break
            if best is not None:break
        pos.append((best,e))
    out[h]=pos
    if any(p is None for p,_ in pos):bad.append(h)
json.dump(out,open('/tmp/mal_sg.json','w'))
print(len(out),'bad',bad)
for h in list(out)[:6]:print(h,out[h],len(rows[h]))
