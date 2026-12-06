#!/usr/bin/env python3
"""English / Bengali tabs for Urdu hadith books (owner 06-12-2026): a row gets the translation of a twin row of another site book ONLY when the Arabic text (letters, no harakat) is identical; rows without a twin get nothing. Targets with fewer than MIN matched rows are skipped."""
import json,re,hashlib,os,sys
os.chdir(os.path.join(os.path.dirname(__file__),'..','..','..'))
MIN=30;CH=180000
s=open('coll/index.js',encoding='utf8').read()
a=s.index('(')+1;b=s.rindex(')');head,tail=s[:a],s[b:]
reg=json.loads(s[a:b]);R={x['key']:x for x in reg}
HAR=re.compile('[ً-ٰٟۖ-ۭـ]')
def norm(t):
    t=HAR.sub('',t);t=re.sub('[أإآٱ]','ا',t);t=t.replace('ى','ي').replace('ة','ه')
    return re.sub('[^ء-ي]','',t)
def load(key,lang):
    rows={}
    for x,y,fn in R[key]['files'].get(lang,[]):
        t=open('coll/'+fn,encoding='utf8').read()
        for r in json.loads(t[t.index('[',t.index(',',t.index(',')+1)):t.rindex(')')]):rows[r[0]]=r[1]
    return rows
orig={k:set(x.get('langs') or []) for k,x in R.items()}
def write(key,lang,rows,n):
    out=[];cur=[];size=0
    for r in rows:
        cur.append(r);size+=len(r[1])*2
        if size>CH:out.append(cur);cur=[];size=0
    if cur:out.append(cur)
    files=[]
    for i,ch in enumerate(out,1):
        body='COLLDATA(%s,%s,%s);'%(json.dumps(key),json.dumps(lang),json.dumps(ch,ensure_ascii=False,separators=(',',':')))
        fn='%s_%s_%d_%s.js'%(key,lang,i,hashlib.md5(body.encode()).hexdigest()[:6]);open('coll/'+fn,'w',encoding='utf8').write(body)
        files.append([ch[0][0],(out[i][0][0]-1) if i<len(out) else R[key]['count'],fn])
    files[0][0]=1
    return files
for lang in ('en','bn'):
    idx={}
    for k,x in R.items():
        if lang in orig[k] and 'ar' in x['files'] and not x.get('prose'):
            ar=load(k,'ar');tr=load(k,lang)
            for i,t in ar.items():
                if i in tr:
                    n=norm(t)
                    if len(n)>30:idx.setdefault(n,(k,tr[i]))
    for k,x in R.items():
        if 'ur' in orig[k] and lang not in orig[k] and not x.get('prose') and 'ar' in x['files']:
            ar=load(k,'ar');rows=[];src=set()
            for i,t in sorted(ar.items()):
                m=idx.get(norm(t))
                if m:rows.append([i,m[1]]);src.add(m[0])
            if len(rows)<MIN:continue
            x['files'][lang]=write(k,lang,rows,len(rows))
            x['langs']=list(dict.fromkeys(list(x.get('langs') or [])+[lang]))
            if len(src)==1 and R[list(src)[0]].get('trn',{}).get(lang):x.setdefault('trn',{})[lang]=R[list(src)[0]]['trn'][lang]
            print(lang,k,len(rows),'of',len(ar),sorted(src))
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
