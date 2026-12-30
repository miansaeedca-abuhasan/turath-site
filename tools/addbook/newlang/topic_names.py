# builds XTPN (84 topic names per language) from topic_names/<lang>.txt and injects it into index.html (re-runnable)
import json,glob,os,re
d=os.path.join(os.path.dirname(__file__),'topic_names')
en=open(d+'/en.txt',encoding='utf8').read().split('\n')
X={}
for f in sorted(glob.glob(d+'/*.txt')):
    l=os.path.basename(f)[:-4]
    if l=='en':continue
    v=open(f,encoding='utf8').read().rstrip('\n').split('\n')
    assert len(v)==84,(l,len(v));X[l]=v
VH=json.load(open(d+'/vh.json',encoding='utf8'))
p='index.html';s=open(p,encoding='utf8').read()
blk="/*XTPN*/const XTPE="+json.dumps(en,ensure_ascii=False)+";const XTPN="+json.dumps(X,ensure_ascii=False)+";/*XTPN-END*/\n"
if '/*XTPN*/' in s:
    s=re.sub(r'/\*XTPN\*/.*?/\*XTPN-END\*/\n',lambda m:blk,s,flags=re.S)
else:
    a="const XLUK="
    s=s.replace(a,blk+a,1)
    a2="const U=XLU[ui];"
    assert s.count(a2)==1
    s=s.replace(a2,a2+"if(XTPN[ui])XTPE.forEach((k,i)=>{M[k]=XTPN[ui][i]});")
    s=s.replace("if(ui==='en'||(!XLX[ui]&&!XLU[ui]))return;","if(ui==='en'||(!XLX[ui]&&!XLU[ui]&&!XTPN[ui]))return;")
open(p,'w',encoding='utf8').write(s)
print(len(X),'languages')

s=open(p,encoding='utf8').read()
s=re.sub(r'const XVH=\{.*?\};const XAU=',lambda m:'const XVH='+json.dumps(VH,ensure_ascii=False)+';const XAU=',s,count=1,flags=re.S)
open(p,'w',encoding='utf8').write(s)
