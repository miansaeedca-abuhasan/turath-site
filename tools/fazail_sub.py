# adds the six «N-1» sub-hadith (Arabic + takhrij + owner's Urdu) to their parent rows of `fazail`
import json,re,glob,sys
ROW={'10345':542,'10346':543,'10388':585,'10392':589,'10398':595,'10403':600}
NP={542:3,543:1,585:1,589:1,595:1,600:1}
UR={}
lines=[l.strip() for l in open(sys.argv[1],encoding='utf8') if l.strip() and not set(l.strip())<=set('-')]
txt=lines[-6:]
for n,t in zip(ROW,txt): UR[n]=t
sub={}
for f in glob.glob('data/h/*.js'):
    t=open(f,encoding='utf8').read()
    for n in ROW:
        ad=''.join(chr(0x660+int(c)) for c in n)
        m=re.search(r'"%s-١ — ([^"]*)"((?:,"[^"]*")*?)\],"takhrij"'%ad,t)
        if m:
            el=[re.sub('[\ue000\ue001]','',x) for x in re.findall(r'"([^"]*)"',m.group(2))]
            sub[n]=(m.group(1),el)
def split(f):
    t=open(f,encoding='utf8').read();i=t.index('",[[')+2;j=t.rindex(']')+1
    return t[:i],json.loads(t[i:j]),t[j:]
def save(f,h,rows,tl): open(f,'w',encoding='utf8').write(h+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+tl)
for lang,f in (('ar','coll/fazail_ar_1_2dc288.js'),('ur','coll/fazail_ur_1_0f0c3a.js')):
    h,rows,tl=split(f);d={r[0]:r for r in rows}
    for n,rid in ROW.items():
        a,tk=sub[n]
        r=d[rid];ps=r[1].split('\n')
        if lang=='ur':
            # drop an already merged sub block (Arabic « » line, takhrij line, Urdu line)
            ps=ps[:NP[rid]]
            ps+=['«%s»'%a,tk[-1],UR[n]]
        else:
            if any(a[:30] in p for p in ps): continue
            ps+=[a]+tk
        r[1]='\n'.join(ps)
    save(f,h,rows,tl)
print('ok')
