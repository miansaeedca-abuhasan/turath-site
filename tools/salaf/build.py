#!/usr/bin/env python3
"""Rebuild the extra part of the «سلف صالحین» book (siyar) from tools/salaf/add/*.json.
Base rows 1..2174 / sections 1..907 stay untouched (tools/salaf/base). Each addition is a person from
Siyar A'lam an-Nubala (sh10906): Arabic = chosen sentences copied verbatim (rank marks and footnote marks removed),
Urdu = hand-written translation, every row labelled with volume/page and linked to the source row."""
import json,re,glob,hashlib,os,sys,subprocess
# sahaba among the early sections (owner 16-12-2026): shown in the Companions box (grp 0); decided from Isaba / Siyar
GRP_OVR={4:0,3:0,2:0,1:0,28:0,29:0,24:0,25:0,26:0,27:0,20:0,21:0,22:0,23:0,17:0,18:0,14:0,15:0,16:0,19:0,13:0,12:0,11:0,10:0,7:0,8:0,5:0,6:0,9:0,34:0,43:0,38:0,39:0,42:0,44:0,48:0,49:0,51:0}
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from seg import row,segs
from pages import locate
B='tools/salaf/base/'
md=lambda b:hashlib.md5(b).hexdigest()[:6]
CLEAN=[(r'\s*\*+\s*(\([^)\d]*\))?',' '),(r'\s*\([\d٠-٩]+[)»]\s*',' '),(r'\s*\(\d+»\s*',' ')]
def clean(t):
    for a,b in CLEAN: t=re.sub(a,b,t)
    return re.sub(r'\s+([،:؛.])',r'\1',re.sub(r'\s{2,}',' ',t)).strip()
def cutfrom(text,sub):
    # drop everything before `sub` (written without vowel marks) - used to trim a chain of narrators from the start of a sentence
    keep=[(i,c) for i,c in enumerate(text) if not re.match(r'[\u064b-\u0652\u0670]',c)]
    flat=''.join(c for i,c in keep);k=flat.find(sub)
    if k<0: raise SystemExit('cut text not found: '+sub)
    return text[keep[k][0]:]
def L(p):
    t=open(p,encoding='utf8').read();return json.loads(t[t.index('",[')+2:t.rindex(')')])
def label(pg):
    byj={}
    for j,p in pg: byj.setdefault(j,[]).append(p)
    out=[]
    for j,ps in byj.items():
        ps=sorted(set(ps));out.append('%d/%s'%(j,'، '.join(str(p) for p in ps)))
    return 'مصدر: سیر اعلام النبلاء ('+'؛ '.join(out)+')'

# one scholar's statement = one line (owner 30-11-2026): a sentence that opens a NEW attribution
# («X کہتے ہیں:», «X نے کہا:», «(امام ذہبی نے) فرمایا:») starts a new paragraph; a continuation by the same
# speaker («انہوں نے کہا:», «اور کہا:») stays with it. Quotes ’’…‘‘ and {{notes}} are never cut.
_SV=r'(?:کہتے\s+ہیں|کہتے\s+سنا|کہتے\s+تھے|نے\s+کہا|نے\s+فرمایا|فرماتے\s+ہیں|فرماتے\s+سنا|بیان\s+کرتے\s+ہیں|نے\s+بیان\s+کیا|نے\s+بتایا|بتایا|نے\s+لکھا|لکھتے\s+ہیں|فرمایا|کہا|سے\s+سنا)'
_CONT=re.compile(r'^\s*(?:انہوں\s+نے|اور\s+(?:کہا|فرمایا|انہوں|ان)|پھر|اس\s+پر|وہ\s|ان\s)')
def split_para(s):
    parts=[];depth=0;i=0;start=0;n=len(s)
    cuts=[]
    while i<n:
        c=s[i]
        if s.startswith('{{',i):
            j=s.find('}}',i)
            i=(j+2) if j>=0 else n;continue
        if c=='’' and s.startswith('’’',i): depth+=1;i+=2;continue
        if c=='‘' and s.startswith('‘‘',i): depth=max(0,depth-1);i+=2;continue
        if depth==0 and c in '۔!؟':
            j=i+1
            if s.startswith('{{',j):
                k=s.find('}}',j);j=(k+2) if k>=0 else n
            while j<n and s[j] in ' \n': j+=1
            if j<n and j>i+1 or (j<n and s[i+1:j]==''): pass
            cuts.append((i+1 if not s.startswith('{{',i+1) else j,j))
        i+=1
    out=[];last=0
    for a,b in cuts:
        if b>=n or b<=last: continue
        rest=s[b:]
        head=rest.split(':',1)[0] if ':' in rest[:140] else ''
        if not head or _CONT.match(rest) or len(head)>130 or re.search('[۔!؟]',head) or re.match(r'\s*(?:\((?!\s*امام)|اور\s+کچھ|میں|فرمایا|کہا|جب|تو|ہم|تب|یعنی|اور\s+میں)\b',rest): continue
        if not re.search(_SV,head) and not re.match(r'\s*\(?\s*امام\s+ذہبی',rest): continue
        if len(s[last:a].strip())<25: continue
        out.append(s[last:a].strip());last=b
    out.append(s[last:].strip())
    return [x for x in out if x]
def main():
    meta=json.load(open(B+'meta.json',encoding='utf8'))
    ar=L(B+'siyar_ar.js');ur=L(B+'siyar_ur.js')
    n=meta['count'];sec=meta['sections'];heads=meta['heads'];kind=meta['kind']
    ar2=[];ur2=[]
    for f in sorted(glob.glob('tools/salaf/add/*.json')):
        for P in json.load(open(f,encoding='utf8')):
            first=n+1;sid=len(sec)+1
            rep=P.get('replace')   # a person who already has a short entry in the book: the detailed text takes over THAT section (same place, same title); the old short rows are no longer part of any section
            if P.get('head') and not rep: heads.append([sid,P['head'][0],P['head'][1]])
            S=segs(row(P['row']));PG=locate(S)
            for para in P['paras']:
                sg=para['s'];fr=para.get('from',{});txt=' '.join(clean(cutfrom(S[i],fr[str(i)]) if str(i) in fr else S[i]) for i in sg)
                pg=[PG[i] for i in sg]
                n+=1
                ar2.append([n,txt,label(pg),['sh10906',P['row']]]);ur2.append([n,para['ur']])
                kind+='0'
            if rep:
                o=[x for x in sec if x[0]==rep][0];o[2]=first;o[3]=n
                if rep in GRP_OVR: o[5:]=[{'grp':GRP_OVR[rep]}]
            else: sec.append([sid,P['ur'],first,n,P['ar']])
    # persons that had no section in the base list (owner 07-12-2026): ids continue after the add/ sections (911, 912 …); `grp` 0/1/2 = Companions / Tabi'un / Followers of the Tabi'un (front-page box)
    NS=json.load(open('tools/salaf/new_sections.json',encoding='utf8'))
    for x in NS: sec.append([len(sec)+1,x['ur'],0,0,x['ar'],{'grp':x['grp']}])
    for f in sorted(glob.glob('tools/salaf/bio/*.json')):
        for P in json.load(open(f,encoding='utf8')):
            n+=1;rep=P['replace'];first=n
            fns=[];UD=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
            def conv(m):
                fns.append(m.group(1).strip());return '\x01%d\x02'%len(fns)
            lines=[]
            for part in P['parts']:
                lines.append('§'+part['h'])
                for para in [q for pp in part['p'] for q in split_para(pp)]:
                    s=re.sub(r'\{\{(.+?)\}\}',conv,para,flags=re.S)
                    s=s.translate(UD)
                    lines.append(re.sub('\x01(\\d+)\x02',lambda m:'('+m.group(1).translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789'))+')',s))
            fnl=[]  # owner 07-12-2026: no «نوٹ: جلد اور صفحہ…» lead line, references only
            fnl+=['(%d) %s'%(i+1,re.sub(r'(?<=[۰-۹])/(?=[۰-۹])','؍',x.translate(UD))) for i,x in enumerate(fns)]
            ur2.append([n,'\n'.join(lines),'',{'fn':'\n'.join(fnl)}])
            A=P['arabic']
            if A.get('text'):
                ar2.append([n,A['text'],A['label'],[A.get('book','sh12397'),A['row']]]);kind+='0'
                o=[x for x in sec if x[0]==rep][0];o[2]=first;o[3]=n
                if rep in GRP_OVR: o[5:]=[{'grp':GRP_OVR[rep]}]
                continue
            S=segs(row(A['row']))
            try: PG=locate(S)
            except SystemExit: PG=locate(S[1:]);PG=[PG[0]]+PG   # the first sentence is not found in the epub (title line differs): it takes the page of the second
            
            if A.get('upto'): S=S[:A['upto']]
            ps=[];cur=None
            for i,sg in enumerate(S):
                if i<A.get('from',0): continue
                c=clean(sg)
                if not c: continue
                if cur is not None and PG[i]==cur[0]: cur[1].append(c)
                else:
                    cur=[PG[i],[c]];ps.append(cur)
            ar2.append([n,'\n'.join(' '.join(x[1]) for x in ps),A['label'],['sh10906',A['row']]])
            kind+='0'
            o=[x for x in sec if x[0]==rep][0];o[2]=first;o[3]=n
            if rep in GRP_OVR: o[5:]=[{'grp':GRP_OVR[rep]}]
    old=glob.glob('coll/siyar_ar_2_*.js')+glob.glob('coll/siyar_ur_2_*.js')
    for o in old: os.remove(o)
    files={}
    for lg,rows in (('ar',ar2),('ur',ur2)):
        body=json.dumps(rows,ensure_ascii=False,separators=(',',':'))
        data=('COLLDATA("siyar","%s",%s);'%(lg,body)).encode()
        fn='siyar_%s_2_%s.js'%(lg,md(data));open('coll/'+fn,'wb').write(data);files[lg]=fn
    idx=open('coll/index.js',encoding='utf8').read()
    j=json.loads(idx[idx.index('(')+1:idx.rindex(')')])
    s=[x for x in j if x['key']=='siyar'][0]
    s['sections']=sec;s['heads']=heads;s['kind']=kind;s['count']=n
    s['files']={'ar':[[1,2174,'siyar_ar_1_83891d.js'],[2175,n,files['ar']]],'ur':[[1,2174,'siyar_ur_1_9cd2c3.js'],[2175,n,files['ur']]]}
    open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(j,ensure_ascii=False,separators=(',',':'))+')')
    o=json.load(open('offline.json',encoding='utf8'));g=[x for x in o['groups'] if x['id']=='c_siyar'][0]
    g['f']=[x for x in g['f'] if '_1_' in x[0]]
    for fn in files.values():
        p='coll/'+fn;h=md5=hashlib.md5(open(p,'rb').read()).hexdigest()[:10];g['f'].append([p,h,p,os.path.getsize(p)])
    g['b']=sum(x[3] for x in g['f'])
    open('offline.json','w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
    subprocess.check_call(['python3','tools/rehash.py'])
    subprocess.check_call(['sed','-i','1s/turath-[0-9]*/turath-'+__import__('time').strftime('%Y%m%d%H%M')+'/','sw.js'])
    print('rows',n,'sections',len(sec))
main()
