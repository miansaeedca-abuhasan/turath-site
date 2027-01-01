# Alawi entries (after the muqaddima) that the align step could not pair with a site row because the Turkish edition prints several
# narrations in ONE row: find the row whose Arabic contains the entry -> /tmp/mal_attach.json {host row id: [alawi index,...]}
import json,re,glob,unicodedata,sys,collections,bisect
d=json.load(open(sys.argv[1],encoding='utf-8'))
res={int(k):v[0] for k,v in json.load(open('/tmp/mal_align.json')).items()}
rows={}
for fn in glob.glob('coll/muslim_ar_[12]_*.js'):
    s=open(fn,encoding='utf-8').read()
    for r in json.loads(s[s.index(',[[')+1:s.rindex(')')]):rows[r[0]]=r[1]
def W(t):
    t=unicodedata.normalize('NFKD',t);t=re.sub('[\u064b-\u065f\u0670\u0640]','',t);t=t.translate(str.maketrans('أإآىةؤئ','ااايهوي'))
    return re.findall('[\u0621-\u064a]+',t)
def sh(w,n=4):return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
idx=collections.defaultdict(set)
for i,t in rows.items():
    for g in sh(W(t)):idx[g].add(i)
att=collections.defaultdict(list);left=[];M=sorted(res)
for i in range(104,len(d)):
    if i in res or d[i].get('type')=='front':continue
    a=sh(W(d[i]['arabic']));cnt=collections.Counter()
    for g in a:
        for r in idx.get(g,()):cnt[r]+=1
    if cnt and a:
        h,c=cnt.most_common(1)[0]
        if c/len(a)>=0.5:att[h].append(i);continue
    k=bisect.bisect_left(M,i);lo=res[M[k-1]] if k else None;hi=res[M[k]] if k<len(M) else None
    if lo is not None and hi is not None and hi-lo<=3:
        a2=sh(W(d[i]['arabic']),2);best=max(((len(a2&sh(W(rows[r]),2))/max(1,len(a2)),r) for r in range(lo,hi+1)))
        if best[0]>=0.6:att[best[1]].append(i);continue
    left.append(i)
json.dump({'att':att,'left':left},open('/tmp/mal_attach.json','w'))
print('attached',sum(len(v) for v in att.values()),'to',len(att),'rows; left',len(left),left)
