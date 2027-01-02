# Apply Muse's corrected Tuhfat al-Muslim JSON (old vs new diff) in place to the muslim Urdu layer (u2 / f2 / k) and the front pieces.
# usage: python3 tools/addbook/muslim_alawi/apply_corrected.py <old.json> <new.json>   (needs /tmp/mal_align.json for fields that were empty before)
import json,re,sys,glob,os,hashlib
sys.path.insert(0,'tools/addbook/tazkira3')
from common import quotes,sayyidna
OLD,NEW=sys.argv[1],sys.argv[2];KEY='muslim'
src=open('tools/addbook/muslim_alawi/build.py',encoding='utf-8').read()
ns={'re':re,'quotes':quotes,'sayyidna':sayyidna,'json':json}
exec(src[src.index('DOT='):src.index('A={}')],ns);clean=ns['clean'];sharh=ns['sharh']
o=json.load(open(OLD,encoding='utf-8'));d=json.load(open(NEW,encoding='utf-8'))
res={int(k):v[0] for k,v in json.load(open('/tmp/mal_align.json')).items()}
res.pop(24,None);res[19]=7;res.pop(12,None);res[13]=1;res.pop(87,None);res[27]=9
files=sorted(glob.glob('coll/%s_ur_*.js'%KEY),key=lambda p:int(re.search(r'_ur_(\d+)_',p).group(1)))
data={}
for fn in files:
    s=open(fn,encoding='utf-8').read();data[fn]=json.loads(s[s.index(',[[')+1:s.rindex(')')])
allrows=[r for fn in files for r in data[fn]]
byid={r[0]:r for r in allrows}
FLD=(('urdu','u2',clean),('sharh','f2',sharh),('takhreej','k',lambda t:t.strip()))
changed=0;empty=0;miss=[]
for idx,(a,b) in enumerate(zip(o,d)):
    if a==b or 'urdu' not in a:continue
    for fld,k,fn in FLD:
        if a.get(fld)==b.get(fld):continue
        ov=fn(a[fld]);nv=fn(b[fld])
        if ov==nv:continue
        if ov:
            hits=[r for r in allrows if len(r)>3 and ov in r[3].get(k,'')]
            if len(hits)!=1:miss.append((idx,k,len(hits)));continue
            hits[0][3][k]=hits[0][3][k].replace(ov,nv);changed+=1
        else:
            rid=res.get(idx)
            r=byid.get(rid) if rid else None
            if r is None or len(r)<4 or r[3].get('u2','')[:40]!=clean(b['urdu'])[:40] and clean(b['urdu'])[:40] not in r[3].get('u2',''):
                miss.append((idx,k,'norow'));continue
            if k in r[3]:miss.append((idx,k,'present'));continue
            r[3][k]=nv;empty+=1
print('replaced',changed,'added-where-empty',empty,'unresolved',miss)
# front pieces (intro)
REG=json.loads((lambda s:s[s.index('COLLS(')+6:s.rindex(')')])(open('coll/index.js',encoding='utf8').read()))
E=[e for e in REG if e['key']==KEY][0]
fc=0
for i,(a,b) in enumerate(zip(o,d)):
    if a.get('type')=='front' and a!=b and a.get('text')!=b.get('text'):
        for _,ps in E['intro']:
            for j,p in enumerate(ps):
                pass
        ot=[clean(l) for l in a['text'].split('\n') if clean(l)];nt=[clean(l) for l in b['text'].split('\n') if clean(l)]
        print('front changed',i,len(ot),len(nt))
        for _,ps in E['intro']:
            for j,p in enumerate(ps):
                if p in ot and p not in nt:
                    k=ot.index(p)
                    if k<len(nt) and len(ot)==len(nt):ps[j]=nt[k];fc+=1
print('front paragraphs replaced',fc)
# write ur files
newfiles=[]
for fn in files:
    body='COLLDATA("%s","ur",%s)'%(KEY,json.dumps(data[fn],ensure_ascii=False,separators=(',',':')))
    h=hashlib.md5(body.encode()).hexdigest();n=re.sub(r'_[0-9a-f]{6}\.js$','_%s.js'%h[:6],os.path.basename(fn))
    os.remove(fn);open('coll/'+n,'w',encoding='utf8').write(body)
    newfiles.append((os.path.basename(fn),n,h[:10],len(body.encode())))
for (oldn,n,h,sz),ent in zip(newfiles,E['files']['ur']):ent[2]=n
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
print('files',len(newfiles))
# (the «مقدمۃ الکتاب (امام مسلم رحمہ اللہ)» intro entry = paras of front pieces 9,10,11,104 was rebuilt from the new file the same way build2.py builds it)
