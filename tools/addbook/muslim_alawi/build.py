# Tuhfat al-Muslim (Maulana Abdul Aziz Alawi) as the second Urdu translation tab of `muslim`.
# usage: python3 tools/addbook/muslim_alawi/build.py <json>   (run align.py first: writes /tmp/mal_align.json)
import json,re,sys,os,glob,hashlib
sys.path.insert(0,'tools/addbook/tazkira3')
from common import quotes,sayyidna
SRC=sys.argv[1];KEY='muslim'
d=json.load(open(SRC,encoding='utf-8'))
res={int(k):v for k,v in json.load(open('/tmp/mal_align.json')).items()}
DOT=re.compile(r'^[\s.·…]{3,}')
def clean(t):
    t=quotes(t); t=sayyidna(t)
    return re.sub(r'[ \t]+',' ',t).strip()
def sharh(s):
    out=[];seenF=False;seenM=False
    for ln in s.split('\n'):
        ln=ln.strip()
        if not ln:continue
        ln=ln.replace('مفردات الحديث','مفردات الحدیث')
        m=re.match(r'^مفردات الحدیث\s*[:：]\s*(.*)$',ln)
        if m:
            out.append('§مفردات الحدیث');seenF=False
            if m.group(1).strip():out.append(clean(m.group(1)))
            continue
        m=re.match(r'^(?:فائدہ|فوائد|فایدہ|فوائد و مسائل)\s*[:：]\s*(.*)$',ln)
        if m:
            if not seenF:out.append('§فوائد و مسائل');seenF=True
            r=DOT.sub('',m.group(1)).strip()
            if r:out.append(clean(r))
            continue
        out.append(clean(ln))
    return '\n'.join(out)
A={}
ATT={int(k):v for k,v in json.load(open('/tmp/mal_attach.json'))['att'].items()} if os.path.exists('/tmp/mal_attach.json') else {}
DG2=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
def one(x):
    return clean(x['urdu']),sharh(x['sharh']),x['takhreej'].strip()
def lab(x):
    m=re.match(r'\[([\d۰-۹]+)\]',x['number']);return '['+m.group(1).translate(DG2)+']' if m else ''
for hi,(bid,sc) in res.items():
    if bid not in ATT:
        A[bid]=one(d[hi]);continue
    # the Turkish row holds several narrations: all Alawi entries of it, each under its own [number]
    U=[];F=[];K=[]
    for j in sorted([hi]+ATT[bid]):
        x=d[j];u,f,k=one(x);l=lab(x)
        U.append(l+' '+u if l else u)
        if f:F.append('§حدیث '+l+'\n'+f)
        if k:K.append(l+' '+k if l else k)
    A[bid]=('\n'.join(U),'\n'.join(F),'\n'.join(K))
# existing rows
rows=[]
for fn in sorted(glob.glob('coll/%s_ur_*.js'%KEY),key=lambda p:int(re.search(r'_ur_(\d+)_',p).group(1))):
    s=open(fn,encoding='utf-8').read()
    rows+=json.loads(s[s.index(',[[')+1:s.rindex(')')])
nu=nf=nk=0;new=[]
for r in rows:
    r=r[:3]+([] )
    a=A.get(r[0])
    ex={}
    if a:
        ex['u2']=a[0];nu+=1
        if a[1]:ex['f2']=a[1];nf+=1
        if a[2]:ex['k']=a[2];nk+=1
    new.append([r[0],r[1],r[2] if len(r)>2 else '']+([ex] if ex else []))
print('rows',len(rows),'alavi',nu,'sharh',nf,'takhrij',nk)
REG=json.loads((lambda s:s[s.index('COLLS(')+6:s.rindex(')')])(open('coll/index.js',encoding='utf8').read()))
E=[e for e in REG if e['key']==KEY][0]
for f in os.listdir('coll'):
    if f.startswith(KEY+'_ur_'):os.remove('coll/'+f)
files=[];cur=[];size=0
def flush():
    global cur,size
    if not cur:return
    body='COLLDATA("%s","ur",%s)'%(KEY,json.dumps(cur,ensure_ascii=False,separators=(',',':')))
    h=hashlib.md5(body.encode()).hexdigest();name='%s_ur_%d_%s.js'%(KEY,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf8').write(body)
    files.append([cur[0][0],cur[-1][0],name,len(body.encode()),h[:10]]);cur=[];size=0
for r in new:
    cur.append(r);size+=len(r[1])+(len(json.dumps(r[3],ensure_ascii=False)) if len(r)>3 else 0)
    if size>90000:flush()
flush()
E['files']['ur']=[[a,b,n] for a,b,n,_,_ in files]
E['trn']={'ur':'پروفیسر محمد یحییٰ سلطان محمود جلالپوری','en':'Prof. Muhammad Yahya Sultan Mahmood Jalalpuri'}
E['trn2']={'ur':'مولانا عبدالعزیز علوی','en':'Maulana Abdul Aziz Alawi'}
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json'));g=[x for x in o['groups'] if x['id']=='c_'+KEY][0]
g['f']=[x for x in g['f'] if '_ur_' not in x[0]]+[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in files]
g['b']=sum(x[3] for x in g['f'])
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
