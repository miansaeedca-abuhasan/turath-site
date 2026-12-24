# six «N-1» ahadith become full, separate rows 744..749 of `fazail` (owner 23-12-2026); parents lose any glued sub text
import json,re,glob,sys
ROW={'10345':542,'10346':543,'10388':585,'10392':589,'10398':595,'10403':600}
NP={542:3,543:1,585:1,589:1,595:1,600:1}
lines=[l.strip() for l in open(sys.argv[1],encoding='utf8') if l.strip() and not set(l.strip())<=set('-')]
UR=dict(zip(ROW,lines[-6:]))
sub={};en={}
for f in glob.glob('data/h/*.js'):
    t=open(f,encoding='utf8').read()
    for n in ROW:
        ad=''.join(chr(0x660+int(c)) for c in n)
        m=re.search(r'"%s-١ — ([^"]*)"((?:,"[^"]*")*?)\],"takhrij"'%ad,t)
        if m: sub[n]=(m.group(1),[re.sub('[\ue000\ue001]','',x) for x in re.findall(r'"([^"]*)"',m.group(2))])
        m=re.search(r'"%s-1 — ([^"]*)"'%n,t)
        if m: en[n]=m.group(1)
def split(f):
    t=open(f,encoding='utf8').read();i=t.index('",[[')+2;j=t.rindex(']')+1
    return t[:i],json.loads(t[i:j]),t[j:]
def save(f,h,rows,tl): open(f,'w',encoding='utf8').write(h+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+tl)
F={'ar':'coll/fazail_ar_1_2dc288.js','ur':'coll/fazail_ur_1_0f0c3a.js','en':'coll/fazail_en_1_71afd3.js','bn':'coll/fazail_bn_1_c7d17a.js'}
for lang,f in F.items():
    h,rows,tl=split(f);d={r[0]:r for r in rows}
    if lang=='ur':
        for rid in (589,595,600): d[rid][1]='\n'.join(d[rid][1].split('\n')[:NP[rid]])
    rows=[r for r in rows if r[0]<=743]
    ins={}
    for k,n in enumerate(ROW):
        a,tk=sub[n]
        txt={'ar':'\n'.join([a]+tk),'ur':UR[n]+'\n'+tk[-1],'en':en.get(n,''),'bn':''}[lang]
        ins[ROW[n]]=[round(ROW[n]+0.1,1),txt]
    out=[]
    for r in rows:
        out.append(r)
        if r[0] in ins: out.append(ins[r[0]])
    save(f,h,out,tl)
s=open('coll/index.js',encoding='utf8').read();i=s.index('(')+1;j=s.rindex(')')
reg=json.loads(s[i:j]);b=[x for x in reg if x['key']=='fazail'][0]
b['sections']=[x for x in b['sections'] if x[0]<=282]
for n,rid in ROW.items():
    for x in b['sections']:
        if x[3]==rid: x[3]=round(rid+0.1,1)
    b['an'][str(round(rid+0.1,1))]=n+'-1'
b['count']=749

open('coll/index.js','w',encoding='utf8').write(s[:i]+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+s[j:])
print('ok')
