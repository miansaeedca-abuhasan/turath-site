# Muse corrections of 01-01-2027 (90 remaining entries of the 11 books): python3 apply2.py <corrected_90_entries.json>
import json,sys,re,glob,os,hashlib,collections
def jd(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
D=json.load(open(sys.argv[1],encoding='utf-8'))['books']
C=collections.OrderedDict()
for k,b in D.items():
    for ln,lst in b['layers'].items():
        l=re.search(r'\(([a-z]+)\)$',ln).group(1)
        for x in lst:C[(k,l,int(x['id']))]=x['corrected_text']
print(len(C))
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
