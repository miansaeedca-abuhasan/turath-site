"""Shared helpers for registering a new prose/hadith coll book (owner files of 24-12-2026). Run from the repo root."""
import json,hashlib,os,glob,sys
sys.path.insert(0,'tools/pages')
def jd(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def write_files(key,lang,rows,limit=150000):
    for fn in glob.glob('coll/%s_%s_*'%(key,lang)): os.remove(fn)
    fl=[];cur=[];size=0
    def flush():
        nonlocal cur,size
        if not cur: return
        body='COLLDATA("%s","%s",%s)'%(key,lang,jd(cur));h=hashlib.md5(body.encode()).hexdigest()
        name='%s_%s_%d_%s.js'%(key,lang,len(fl)+1,h[:6]);open('coll/'+name,'w',encoding='utf-8').write(body)
        fl.append([cur[0][0],cur[-1][0],name,len(body.encode()),h[:10]]);cur=[];size=0
    for r in rows:
        cur.append(r);size+=len(jd(r))
        if size>limit: flush()
    flush();return fl
def register(key,entry,files_by_lang,extra_files=(),after=None):
    """files_by_lang {lang:[fl,...]}; entry gets files; written at registry end (or after key `after`)."""
    entry=dict(entry);entry['key']=key
    entry['files']={l:[[a,b,n] for a,b,n,_,_ in fl] for l,fl in files_by_lang.items()}
    s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
    A=[e for e in A if e['key']!=key]
    if after and after in [e['key'] for e in A]: A.insert([e['key'] for e in A].index(after)+1,entry)
    else: A.append(entry)
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
    o=json.load(open('offline.json',encoding='utf-8'));o['groups']=[g for g in o['groups'] if g['id']!='c_'+key]
    ff=[['coll/'+n,h,'coll/'+n,sz] for fl in files_by_lang.values() for a,b,n,sz,h in fl]+list(extra_files)
    o['groups'].append({"id":"c_"+key,"k":"books","n":{"ur":entry['ur'],"en":entry['en'],"ar":entry['ar']},"f":ff,"b":sum(x[3] for x in ff)})
    open('offline.json','w',encoding='utf-8').write(jd(o))
