#!/usr/bin/env python3
"""Al-Mustadrak: the notes of al-Dhahabi's Talkhis sit inside the Arabic row «… [التعليق - من تلخيص الذهبي]N - note» and as the last line of the Urdu row
«تعلیق (تلخیص الذہبی سے): N - note». Both become a blue call-mark «(1)» at the end of the text + the note in the row's notes box (ext.fn). (owner 24-12-2026)
Run after urdu14/build.py for hakim, then offsync.py hakim, tools/rehash.py."""
import json,re,hashlib,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
s=open('coll/index.js',encoding='utf8').read();a=s.index('(')+1;b=s.rindex(')');head,tail=s[:a],s[b:]
reg=json.loads(s[a:b]);x={r['key']:r for r in reg}['hakim']
TAGA=re.compile(r'\s*\[التعليق - من تلخيص الذهبي\]\s*')
TAGU=re.compile(r'\n?\s*(?:تعلیق \(تلخیص الذہبی سے\):|\[[^\]\n]{0,40}تعلیق[^\]\n]{0,40}\]|ذہبی نے تلخیص میں کہا:)\s*')
NUM=re.compile(r'^\(?([0-9٠-٩۰-۹]+)\)?\s*[-–۔:]?\s*')
def split(text,TAG,label):
    parts=TAG.split(text)
    if len(parts)<2:return text,None
    body=parts[0].rstrip();notes=[]
    for k,p in enumerate(parts[1:],1):
        p=p.strip();m=NUM.match(p);n=''
        if m:n=' ('+m.group(1)+')';p=p[m.end():]
        notes.append('(%d) %s%s: %s'%(k,label,n,p.strip()))
    marks=''.join(' (%d)'%k for k in range(1,len(notes)+1))
    return body+marks,'\n'.join(notes)
def rewrite(lang,TAG,label):
    rowsall=[];
    for f in x['files'][lang]:
        t=open('coll/'+f[2],encoding='utf8').read();d=json.loads(t[t.index('[['):t.rindex(']]')+2])
        rowsall+=d;os.remove('coll/'+f[2])
    n=0;out=[]
    for r in rowsall:
        t,fn=split(r[1],TAG,label) if isinstance(r[1],str) and not (len(r)>3 and isinstance(r[3],dict) and r[3].get('fn')) else (r[1],None)
        if fn:
            ext=dict(r[3]) if len(r)>3 and isinstance(r[3],dict) else {}
            ext['fn']=fn;r=[r[0],t,"",ext];n+=1
        out.append(r)
    chunks=[];cur=[];size=0
    for r in out:
        cur.append(r);size+=len(r[1])*3
        if size>180000:chunks.append(cur);cur=[];size=0
    if cur:chunks.append(cur)
    files=[]
    for i,ch in enumerate(chunks,1):
        body='COLLDATA(%s,%s,%s);'%(json.dumps('hakim'),json.dumps(lang),json.dumps(ch,ensure_ascii=False,separators=(',',':')))
        fn='hakim_%s_%d_%s.js'%(lang,i,hashlib.md5(body.encode()).hexdigest()[:6]);open('coll/'+fn,'w',encoding='utf8').write(body)
        files.append([ch[0][0],(chunks[i][0][0]-1) if i<len(chunks) else x['count'],fn])
    files[0][0]=1;x['files'][lang]=files;print(lang,n,'rows with notes')
rewrite('ur',TAGU,'تعلیق (تلخیص الذہبی سے)')
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
