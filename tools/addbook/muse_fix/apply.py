# Muse corrections of 01-01-2027 (broken characters + foreign-script letters) for 11 books, all layers: replace the row text, keep the row's ext.
# usage: python3 tools/addbook/muse_fix/apply.py <broken_chars_corrections.json> <script_corrections.json>
import json,sys,re,glob,os,hashlib,collections
def jd(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
B=json.load(open(sys.argv[1],encoding='utf-8'));S=json.load(open(sys.argv[2],encoding='utf-8'))
BK={'Sunan_Abu_Dawud':'abudawud','Sunan_Ibn_Majah':'ibnmajah','Mustadrak_Hakim':'hakim','Shamail_Tirmidhi':'shamail','Jami_Tirmidhi':'tirmidhi','Sunan_Daraqutni':'sh9771','Sunan_Darimi':'darimi','Sahih_Muslim':'muslim','Sunan_Nasai':'nasai','Sahih_Bukhari':'bukhari'}
FL={'urdu':'ur','gujarati':'gu','hindi':'hi','roman_urdu':'rur','pashto':'ps','nepali':'ne'}
def key(fn):
    for a,b in BK.items():
        if fn.startswith(a):return b
    raise SystemExit('unknown file '+fn)
C=collections.OrderedDict();src=collections.Counter()
for fn,lst in B.items():
    for x in lst:
        for f,l in FL.items():
            if f in x:C[(key(fn),l,x['id'])]=x[f];src['broken']+=1
for fn,v in S['files'].items():
    for x in v['corrections']:
        k=(key(fn),FL[x['field']],x['id'])
        if k in C and C[k]!=x['corrected_text']:print('CONFLICT',k)
        C[k]=x['corrected_text'];src['script']+=1
print(len(C),dict(src))
s=open('coll/index.js',encoding='utf-8').read();REG=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);E={e['key']:e for e in REG}
o=json.load(open('offline.json',encoding='utf-8'))
by=collections.defaultdict(dict)
for (k,l,i),t in C.items():by[(k,l)][i]=t
done=miss=0
for (k,l),m in by.items():
    e=E[k];g=[x for x in o['groups'] if x['id']=='c_'+k][0]
    for fe in e['files'][l]:
        ids=[i for i in m if fe[0]<=i<=fe[1]]
        if not ids:continue
        path='coll/'+fe[2];t=open(path,encoding='utf-8').read();head=t[:t.index(',[[')+1];rows=json.loads(t[len(head):t.rindex(')')])
        for r in rows:
            if r[0] in m:r[1]=m[r[0]];ids.remove(r[0]) if r[0] in ids else 0;done+=1
        body=head+jd(rows)+')';h=hashlib.md5(body.encode()).hexdigest()
        new=re.sub(r'_[0-9a-f]{6}\.js$','_'+h[:6]+'.js',fe[2]);open('coll/'+new,'w',encoding='utf-8').write(body)
        if new!=fe[2]:os.remove(path)
        for x in g['f']:
            if x[0]=='coll/'+fe[2]:x[0]=x[2]='coll/'+new;x[1]=h[:10];x[3]=len(body.encode())
        fe[2]=new;g['b']=sum(x[3] for x in g['f'])
    left=[i for i in m if not any(fe[0]<=i<=fe[1] for fe in e['files'][l])]
    if left:miss+=len(left);print('no row in',k,l,left[:5])
open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(REG)+')')
open('offline.json','w',encoding='utf-8').write(jd(o))
print('patched rows',done,'without file',miss)
