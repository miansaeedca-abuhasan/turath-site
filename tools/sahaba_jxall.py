# builds <out>/jxall.json {jx:{jami num:[[book,row],..]}, rows:{book:{row:arabic text}}, ur:{book:{row:urdu text}}} for the Jami numbers given, and <out>/jstruct.json (copy of /tmp/jstruct.json made with node, see CLAUDE.md §10)
# usage: sahaba_jxall.py <out dir> <numbers file (json list)>
import json,glob,sys,os,re
out=sys.argv[1];nums=set(json.load(open(sys.argv[2])));os.makedirs(out,exist_ok=True)
def rows(f):
    s=open(f,encoding='utf8').read();return json.loads(s[s.index('[['):s.rindex(']')+1])
t=open('coll/index.js',encoding='utf8').read();reg=json.loads(t[t.index('COLLS(')+6:t.rindex(')')]);RG={x['key']:x for x in reg}
jx={};need={}
for f in sorted(glob.glob('coll/jx_*.js')):
    k=re.match(r'coll/jx_(.+)_[0-9a-f]{6}\.js',f).group(1)
    if k not in RG:continue
    for no,js in rows(f):
        for j in js.split(','):
            j=int(j)
            if j in nums:
                jx.setdefault(str(j),[]).append([k,no]);need.setdefault(k,set()).add(no)
R={};U={}
for k,ns in need.items():
    x=RG[k];R[k]={};U[k]={}
    for fl in x.get('files',{}).get('ar',[]):
        for r in rows('coll/'+fl[2]):
            if r[0] in ns:R[k][str(r[0])]=r[1]
    for fl in x.get('files',{}).get('ur',[]):
        for r in rows('coll/'+fl[2]):
            if r[0] in ns:U[k][str(r[0])]=r[1]
json.dump({'jx':jx,'rows':R,'ur':U},open(out+'/jxall.json','w'),ensure_ascii=False)
print('numbers',len(nums),'with sources',len(jx),'books',{k:(len(R[k]),len(U[k])) for k in R if R[k]})
