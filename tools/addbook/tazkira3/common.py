# -*- coding: utf-8 -*-
"""shared helpers for the Tazkira books of 29-11-2026 (rows, notes tokens, quotes, registry/offline writer)"""
import os,json,re,hashlib,glob
UD='۰۱۲۳۴۵۶۷۸۹'
def ud(n): return ''.join(UD[int(c)] for c in str(n))
def num(s): return int(''.join(str(UD.index(c)) for c in s))
def digits(t): return re.sub(r'\d+',lambda m:''.join(UD[int(c)] for c in m.group()),t)
rep=[]
def alt(s):
    parts=s.split('"');o=parts[0]
    for j,x in enumerate(parts[1:]): o+=('’’' if j%2==0 else '‘‘')+x
    return o
def nbr(ln):
    o='';st=False;parts=ln.split('"')
    for j,x in enumerate(parts[:-1]):
        o+=x;nxt=parts[j+1];pv=x[-1:];nx=nxt[:1]
        if (pv in ('',' ',':','،','(','\n')) and nx not in ('',' ','۔','،'): q='’’';st=True
        elif pv not in ('',' ') and nx in ('',' ','۔','،',')',':','؟'): q='‘‘';st=False
        elif x.rstrip()[-1:] in ('۔','؟','!'): q='‘‘';st=False
        elif x.rstrip()[-1:]==':' or x.rstrip().endswith(('کہ','ہیں','انہیں','ہے')): q='’’';st=True
        else:
            q='‘‘' if st else '’’';st=not st;rep.append('ambiguous quote alternated: '+ln[max(0,len(o)-25):len(o)+15])
        o+=q
    return o+parts[-1]
def quotes(t):
    t=t.replace('ـ','').replace('”','’’').replace('“','‘‘')
    n=t.count('"')
    if n and n%2==0: return alt(t)
    if n: return nbr(t)
    return t
BAD=re.compile(r'\b(نے|کے|کی|کا|کو|سے|اور|میں|پر|بھی|نہیں|ہے|ہیں|تھے|تھا|وہ|یہ)\b')
SAY=re.compile(r'حضرت((?:\s+[^\s،۔:()؟!]+){1,6}?)\s+رضی اللہ عنہ(ا?)(?![ما])')
cnt_say=[0]
def sayyidna(t):
    def f(m):
        if BAD.search(m.group(1)): return m.group(0)
        cnt_say[0]+=1
        return ('سیدہ' if m.group(2) else 'سیدنا')+m.group(1)+' رضی اللہ عنہ'+m.group(2)
    return SAY.sub(f,t)
class Book:
    def __init__(s): s.notes={};s.rows=[];s.secs=[]
    def nid(s,txt): i=len(s.notes)+1;s.notes[i]=txt;return i
    def flush(s,cur):
        if not cur: return
        txt='\n'.join(cur);lead=[];nt=[];k=[0]
        def lead_(m): lead.append(s.notes[int(m.group(1))]);return ''
        txt=re.sub('\x03(\\d+)\x02',lead_,txt)
        def mk(m): k[0]+=1;nt.append((k[0],s.notes[int(m.group(1))]));return '(%d)'%k[0]
        txt=re.sub('\x01(\\d+)\x02',mk,txt)
        f='\n'.join(lead+['(%d) %s'%(a,b) for a,b in nt])
        s.rows.append([txt,f])
    def emit(s,pars,limit=3500):
        cur=[];size=0
        for p in pars:
            if p.startswith('\x04'):
                if size>1800: s.flush(cur);cur=[];size=0
                p=p[1:]
            elif size>limit and not cur[-1].startswith('§'):
                s.flush(cur);cur=[];size=0
            cur.append(p);size+=len(p)
        s.flush(cur)
    def sec(s,title): s.secs.append([title,len(s.rows)+1])
    def write(s,KEY,meta):
        assert not re.search('[\x01\x02\x03\x04]',''.join(r[0]+r[1] for r in s.rows)),'token left'
        S=[]
        for i,(t,a) in enumerate(s.secs):
            b=(s.secs[i+1][1]-1) if i+1<len(s.secs) else len(s.rows)
            S.append([i+1,t,a,b,''])
        rows=[[i+1,r[0],'',{'fn':r[1]}] if r[1] else [i+1,r[0]] for i,r in enumerate(s.rows)]
        jd=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
        for f in glob.glob(f'coll/{KEY}_*'): os.remove(f)
        files=[];cur=[];size=0
        def fl():
            nonlocal cur,size
            if not cur: return
            body='COLLDATA("%s","ur",%s)'%(KEY,jd(cur));h=hashlib.md5(body.encode()).hexdigest()[:6];name=f'{KEY}_ur_{len(files)+1}_{h}.js'
            open('coll/'+name,'w',encoding='utf-8').write(body)
            files.append([cur[0][0],cur[-1][0],name,len(body.encode()),hashlib.md5(body.encode()).hexdigest()[:10]]);cur=[];size=0
        for r in rows:
            cur.append(r);size+=len(r[1])+(len(r[3]['fn']) if len(r)>3 else 0)
            if size>90000: fl()
        fl()
        e=dict(key=KEY,**meta);e.update({"sections":S,"prose":True,"langs":["ur"],"files":{"ur":[[a,b,n] for a,b,n,_,_ in files]},"count":len(rows)})
        s_=open('coll/index.js',encoding='utf-8').read()
        A=json.loads(s_[s_.index('COLLS(')+6:s_.rindex(')')]);A=[x for x in A if x['key']!=KEY];A.append(e)
        open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
        o=json.load(open('offline.json',encoding='utf-8'));o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
        o['groups'].append({"id":"c_"+KEY,"k":"books","n":{"ur":e['ur'],"en":e['en'],"ar":e['ar']},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in files],"b":sum(x[3] for x in files)})
        open('offline.json','w',encoding='utf-8').write(jd(o))
        rep.append('rows %d, sections %d, notes %d, sayyidna %d'%(len(rows),len(S),len(s.notes),cnt_say[0]))
