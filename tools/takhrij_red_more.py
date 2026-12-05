# FULL Jami takhrij (field takhrij) — same method as tks_red_more.py but the target is the full takhrij; sources: repeat partner's red in takhrij, then the lafz reference.
# (old header) Talkhis takhrij (field tks): colour red the number of the reference that is ALREADY red somewhere else for the same wording. Nothing else is changed.
# Sources, in order: (1) the red number of the hadith's own full Jami takhrij ("takhrij"); (2) the red number of its repeat partner ("rep") in tks;
# (3) the reference whose wording equals the hadith (TURATH_REFS lafz:true), book name matched with aliases (e.g. الحاكم = المستدرك).
# Only if the number stands EXACTLY ONCE in tks and the same book word stands before it in both places. Hadith that already have a red number in tks are never touched.
# usage: tks_red_more.py [--write] <report.json>
import re,json,sys,glob
write='--write' in sys.argv;rep=[a for a in sys.argv[1:] if a!='--write'][0]
S=open('data/meta.js',encoding='utf8').read();i=S.index('window.TURATH_REFS=')+19;d=0;k=i
while True:
    c=S[k]
    if c=='{':d+=1
    elif c=='}':
        d-=1
        if d==0:break
    k+=1
R=json.loads(S[i:k+1])
MK='[-]';RED=re.compile('([^]*)')
STOP={'مسند','الإمام','في','صحيح','سنن','المعجم','الكبير','الأوسط','تفسيره','كتاب','بن','أبي','ابن','أبو','رواه','وصححه','وأحمد'}
AL=[{'الحاكم','المستدرك'},{'الطبراني','المعجم'},{'البخاري','صحيح'},{'أحمد','مسند','الإمام'}]
def norm(w):return re.sub('[ً-ْٰـ]','',w).replace('ّ','')
def words(l):return {norm(w) for w in re.split(r'\s+',re.sub(r'[()،:]',' ',re.sub(MK,'',l))) if len(w)>2 and norm(w) not in STOP}
def same_book(a,b):
    A=words(a);B=words(b)
    if A&B:return True
    for g in AL:
        if A&g and B&g:return True
    return False
def hits(plain,num):return list(re.finditer(r'(?<![\d/])'+num+r'(?![\d/])',plain))
def reds(s):return [x for l in (re.findall(r'\d+',x) for x in RED.findall(s or '') if re.search(r'\d',x)) for x in l]
files=sorted(glob.glob('data/d[0-9]*.js'),key=lambda x:int(re.findall(r'\d+',x)[0]))
# load all hadith (tks, takhrij, rep)
H={};loc={}
for f in files:
    t=open(f,encoding='utf8').read()
    for m in re.finditer(r'\{"num":(\d+),',t):
        n=int(m.group(1));st=m.start();e=t.find('{"num":',m.end());e=len(t) if e<0 else e
        seg=t[st:e];g=lambda k:(lambda x:json.loads('"'+x.group(1)+'"') if x else '')(re.search('"'+k+r'":"((?:[^"\\]|\\.)*)"',seg))
        rp=re.search(r'"rep":\[([\d,]*)\]',seg)
        H[n]={'tks':g('tks'),'tk':g('takhrij'),'rep':[int(x) for x in rp.group(1).split(',') if x] if rp else []}
        loc[n]=(f,st,e)
def mark(tks,num,pos):
    plain=re.sub(MK,'',tks);a=pos;j=0;pi=0
    while pi<a:
        if re.match(MK,tks[j]):j+=1;continue
        j+=1;pi+=1
    while re.match(MK,tks[j]):j+=1
    L=len(num);pre=tks[:j];post=tks[j+L:]
    new=pre[:-1]+'('+num+')'+post[1:] if pre.endswith('(') and post.startswith(')') else pre+''+num+''+post
    assert re.sub(MK,'',new)==plain;return new
res={};left=[]
for n in sorted(H):
    h=H[n];tks=h['tk']
    if not tks or reds(tks) or n<=2242 or re.search('[\ue004\ue006\ue008][^\ue005\ue007\ue009]*\\d',tks):continue  # 1-2242 and hadith with blue/orange/purple numbers are his corrected ones
    plain=re.sub(MK,'',tks);got=None;why=[]
    cands=[]
    for r in h['rep']:
        if r in H and reds(H[r]['tk']):
            for num in reds(H[r]['tk']):cands.append(('rep %d'%r,num,re.sub(MK,'',H[r]['tk'])))
    for x in R.get(str(n),[]):
        if x.get('lafz'):cands.append(('lafz',str(x['number']),x['label']+' '+str(x['number'])))
    for src,num,ctx in cands:
        hs=hits(plain,num)
        if len(hs)!=1:why.append('%s %s found %d'%(src,num,len(hs)));continue
        h0=hs[0];before=plain[max(0,h0.start()-90):h0.start()]
        if src=='lafz':ok=same_book(before,ctx)
        else:
            m=re.search(r'(?<![\d/])'+num+r'(?![\d/])',ctx);ok=bool(m) and same_book(before,ctx[max(0,m.start()-90):m.start()])
        if not ok:why.append('%s %s book differs'%(src,num));continue
        got=(src,num,h0.start());break
    if got:
        res[n]=(got[0],got[1],mark(tks,got[1],got[2]))
    else:left.append((n,why[:3]))
if write:
    byf={}
    for n,(src,num,new) in res.items():byf.setdefault(loc[n][0],[]).append((n,new))
    for f,l in byf.items():
        t=open(f,encoding='utf8').read();l.sort(key=lambda x:-loc[x[0]][1])
        for n,new in l:
            _,st,e=loc[n];seg=t[st:e];tm=re.search(r'"takhrij":"((?:[^"\\]|\\.)*)"',seg)
            t=t[:st]+seg.replace(tm.group(0),'"takhrij":'+json.dumps(new,ensure_ascii=False),1)+t[e:]
        open(f,'w',encoding='utf8').write(t)
json.dump({'done':{n:v[:2] for n,v in res.items()},'left':left},open(rep,'w'),ensure_ascii=False)
import collections
print('marked',len(res),collections.Counter(v[0].split()[0] for v in res.values()),'left',len(left),'write' if write else 'dry')
