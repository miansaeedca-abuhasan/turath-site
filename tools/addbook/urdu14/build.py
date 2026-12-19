#!/usr/bin/env python3
"""Urdu translation tabs (owner 19-12-2026, 15 JSON files 'Urdu-Correct-15-Books'). A site row gets the Urdu text of the entry whose Arabic text matches it (prefix of the letters without harakat, then neighbour-gap similarity); nothing is invented. usage: build.py <res.json {key:[[rowid|null, hindi],...]}>"""
import json,re,hashlib,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
CH=180000
OUT=os.environ.get('UR_OUT','coll/')
PATCH=os.environ.get('UR_PATCH')
s=open('coll/index.js',encoding='utf8').read()
a=s.index('(')+1;b=s.rindex(')');head,tail=s[:a],s[b:]
reg=json.loads(s[a:b]);R={x['key']:x for x in reg}
DIG=str.maketrans('٠١٢٣٤٥٦٧٨٩','۰۱۲۳۴۵۶۷۸۹')
def clean(t):
    t=re.sub(r'^\s*\[[^\]]*\]\s*','',t)
    t=re.sub(r'^\s*[٠-٩0-9۰-۹]+\s*[-۔–]\s*','',t)
    t=t.replace('ﷺ','صلی اللہ علیہ وسلم').translate(DIG)
    t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t.strip()
def write(key,rows):
    out=[];cur=[];size=0
    for r in rows:
        cur.append(r);size+=len(r[1])*3
        if size>CH:out.append(cur);cur=[];size=0
    if cur:out.append(cur)
    files=[]
    for i,ch in enumerate(out,1):
        body='COLLDATA(%s,%s,%s);'%(json.dumps(key),json.dumps('ur'),json.dumps(ch,ensure_ascii=False,separators=(',',':')))
        fn='%s_ur_%d_%s.js'%(key,i,hashlib.md5(body.encode()).hexdigest()[:6]);open(OUT+fn,'w',encoding='utf8').write(body)
        files.append([ch[0][0],(out[i][0][0]-1) if i<len(out) else R[key]['count'],fn])
    files[0][0]=1
    return files
res=json.load(open(sys.argv[1]))
for k,pairs in res.items():
    x=R[k]
    for old in x['files'].get('ur',[]):
        if not PATCH:
            try:os.remove('coll/'+old[2])
            except OSError:pass
    rows={}
    for rid,t in pairs:
        if rid and rid not in rows:
            t=clean(t)
            if t:rows[rid]=t
    rows=[[i,rows[i]] for i in sorted(rows)]
    x['files']['ur']=write(k,rows)
    x['langs']=list(dict.fromkeys(list(x.get('langs') or [])+['ur']))
    print(k,len(rows),'of',x['count'])
if PATCH:json.dump({k:[R[k]['files']['ur'],R[k]['langs']] for k in res},open(PATCH,'w'))
else:open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
