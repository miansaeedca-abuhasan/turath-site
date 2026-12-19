#!/usr/bin/env python3
"""Two NEW small books from the Hindi 15-book zip (owner 19-12-2026): Al-Marasil li-Abi Dawud (543) and the Forty Hadith Qudsi (40), Arabic + Hindi. Also Hindi tab for ibnrajab50 (first 42 = an-Nawawi's forty-two)."""
import json,re,hashlib,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/addbook/hindi15')
ZIP='/tmp/hi15/'
CH=150000
s=open('coll/index.js',encoding='utf8').read();a=s.index('(')+1;b=s.rindex(')');head,tail=s[:a],s[b:]
reg=json.loads(s[a:b]);R={x['key']:x for x in reg}
def cl(t):
    t=t.replace('"n"n','\n').replace('"n','\n').replace('\\n','\n').replace('\\','')
    t=re.sub(r'\(\s*ﷺ\s*\)','(सल्लल्लाहु अलैहि व सल्लम)',t).replace('ﷺ','सल्लल्लाहु अलैहि व सल्लम')
    t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\s*\n\s*','\n',t);return t.strip()
def clar(t):
    t=re.sub(r'^\s*\[\d+/\d+\]\s*','',t);t=re.sub(r'^\s*\d+\s*-\s*','',t)
    t=re.sub(r'\bnn\b','\n',t);t=re.sub(r'ﷺ','صلى الله عليه وسلم',t)
    t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\s*\n\s*','\n',t);return t.strip()
def write(key,lang,rows):
    out=[];cur=[];size=0
    for r in rows:
        cur.append(r);size+=len(r[1])*3
        if size>CH:out.append(cur);cur=[];size=0
    if cur:out.append(cur)
    files=[]
    for i,ch in enumerate(out,1):
        body='COLLDATA(%s,%s,%s);'%(json.dumps(key),json.dumps(lang),json.dumps(ch,ensure_ascii=False,separators=(',',':')))
        fn='%s_%s_%d_%s.js'%(key,lang,i,hashlib.md5(body.encode()).hexdigest()[:6]);open('coll/'+fn,'w',encoding='utf8').write(body)
        files.append([ch[0][0],(out[i][0][0]-1) if i<len(out) else len(rows),fn])
    files[0][0]=1
    return files
NEW=[('marasilabudawud','Al-Marasil-li-Abi-Dawud','المراسيل لأبي داود','Al-Marasil li-Abi Dawud'),('qudsi40','Forty-Hadith-Qudsi','الأحاديث القدسية (الأربعون)','Forty Hadith Qudsi')]
for key,f,arn,en in NEW:
    d=json.load(open(ZIP+f+'-Hindi.json'))['hadiths']
    ar=[[i+1,clar(h['arabic'])] for i,h in enumerate(d)];hi=[[i+1,cl(h['hindi'])] for i,h in enumerate(d)]
    secs=[];hs=[]
    for i,h in enumerate(d,1):
        k=(h['kitab_arabic'],h['kitab'],h['kitab_hindi'])
        if not secs or secs[-1][0]!=k:secs.append([k,i,i])
        else:secs[-1][2]=i
    sections=[[n+1,e[0][1],e[1],e[2],e[0][0]] for n,e in enumerate(secs)]
    e={'key':key,'ar':arn,'ur':arn,'en':en,'sections':sections,'langs':['ar','hi'],'files':{'ar':write(key,'ar',ar),'hi':write(key,'hi',hi)},'count':len(d),'grp':'ar','secL':{'hi':[e[0][2] for e in secs]}}
    reg=[x for x in reg if x['key']!=key]+[e]
    print(key,len(d),len(sections))
# an-Nawawi 42 -> ibnrajab50
import hi_match_lite as M
x=[y for y in reg if y['key']=='ibnrajab50'][0]
ar50=M.load(reg,'ibnrajab50','ar')
dn=json.load(open(ZIP+'Forty-Hadith-of-an-Nawawi-Hindi.json'))['hadiths']
rows=[];used=set()
for h in dn:
    n=M.norm(h['arabic'])[:300];best=None;bs=0.55
    for i,t in ar50.items():
        if i in used:continue
        import difflib
        r=difflib.SequenceMatcher(None,n,M.norm(t)[:300]).ratio()
        if r>bs:bs=r;best=i
    if best:used.add(best);rows.append([best,cl(h['hindi'])])
rows.sort()
print('nawawi matched',len(rows),'of',len(dn))
x['files']['hi']=write('ibnrajab50','hi',rows);x['langs']=list(dict.fromkeys(list(x.get('langs') or [])+['hi']))
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
