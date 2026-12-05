# Full Jami takhrij (field takhrij): a hadith that has exactly ONE reference (TURATH_REFS has one entry) and no red number yet -> that reference's number is red.
# Only when the takhrij holds exactly one number-only bracket. 1-2242 and coloured ones untouched. usage: takhrij_red_single.py [--write] <report.json>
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
files=sorted(glob.glob('data/d[0-9]*.js'),key=lambda x:int(re.findall(r'\d+',x)[0]))
done={};byf={}
for f in files:
    t=open(f,encoding='utf8').read();ch=[]
    for m in re.finditer(r'\{"num":(\d+),',t):
        n=int(m.group(1));st=m.start();e=t.find('{"num":',m.end());e=len(t) if e<0 else e
        seg=t[st:e];tm=re.search(r'"takhrij":"((?:[^"\\]|\\.)*)"',seg)
        if not tm or n<=2242:continue
        tk=json.loads('"'+tm.group(1)+'"')
        if any(re.search(r'\d',x) for x in RED.findall(tk)) or re.search('[]',tk):continue
        if len(R.get(str(n),[]))!=1:continue
        plain=re.sub(MK,'',tk)
        br=[x for x in re.finditer(r'\(([^()]*\d[^()]*)\)',plain) if re.fullmatch(r'[\d\s/:ح،\-–,.]+',x.group(1))]
        if len(br)!=1:continue
        a,b=br[0].start(),br[0].end();j=0;pi=0
        while pi<a:
            if re.match(MK,tk[j]):j+=1;continue
            j+=1;pi+=1
        while re.match(MK,tk[j]):j+=1
        L=b-a;new=tk[:j]+''+tk[j:j+L]+''+tk[j+L:]
        assert re.sub(MK,'',new)==plain and tk[j]=='('
        ch.append((st,e,seg.replace(tm.group(0),'"takhrij":'+json.dumps(new,ensure_ascii=False),1)));done[n]=plain[a:b]
    if ch and write:
        out=[];p=0
        for st,e,s2 in ch:out.append(t[p:st]);out.append(s2);p=e
        out.append(t[p:]);open(f,'w',encoding='utf8').write(''.join(out))
json.dump(done,open(rep,'w'),ensure_ascii=False);print('marked',len(done),'write' if write else 'dry')
