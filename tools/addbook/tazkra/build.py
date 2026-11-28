#!/usr/bin/env python3
"""Tazkirat al-Muhaddithin (Ziauddin Islahi, Dar al-Ablagh Lahore) -> coll book `tazkiramuhaddithinur`.
usage: python3 tools/addbook/tazkra/build.py <Vol1.json> <Vol2.json>   (repo root; then tools/order_tail.py, tools/rehash.py)
Footnote marks (۱)(۲)… are matched to the notes IN ORDER per section (value == next expected note); a mark that does not fit
(years like (۴۳۷), list numbers (۱)(۲) inside the text) stays as written; a note without a mark is an unnumbered lead line of the notes box."""
import os,json,re,sys,hashlib,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
KEY='tazkiramuhaddithinur'
V1=json.load(open(sys.argv[1],encoding='utf-8'));V2=json.load(open(sys.argv[2],encoding='utf-8'))
rep=[]
UD='۰۱۲۳۴۵۶۷۸۹'
def num(s): return int(''.join(str(UD.index(c)) for c in s))
def ud(n): return ''.join(UD[int(c)] for c in str(n))
# Safani «ہندوستانی شروح و تراجم»: list numbers (۱)(۲)… stand beside the note marks; real marks = these occurrence indexes (checked by order of notes 1..9)
REAL={('امام حسن صفانی','ہندوستانی شروح و تراجم'):{1,5,7,8,9,11,13,15,17}}
def fix(t):
    t=t.replace('ـ','')
    t=t.replace('”','’’').replace('“','‘‘')
    # straight quotes: alternate across the whole text when even, else per line when even
    n=t.count('"')
    def alt(s):
        parts=s.split('"');o=parts[0]
        for j,x in enumerate(parts[1:]): o+=('’’' if j%2==0 else '‘‘')+x
        return o
    if n and n%2==0: t=alt(t)
    else:
        out=[]
        for ln in t.split('\n'):
            k=ln.count('"')
            if k and k%2==0: ln=alt(ln)
            elif k: ln=nbr(ln)
            out.append(ln)
        t='\n'.join(out)
    t=re.sub(r'(?<![A-Za-z0-9])(\d{1,2})-(?= )',lambda m:ud(m.group(1))+'-',t)
    return t
def nbr(ln):
    """quotes of a line with an odd count (the print's own unmatched quote): decide by the neighbours, ambiguous ones alternate"""
    o='';st=False;parts=ln.split('"')
    for j,x in enumerate(parts[:-1]):
        o+=x;nxt=parts[j+1]
        pv=x[-1:];nx=nxt[:1]
        if (pv in ('',' ',':','،','(','\n')) and nx not in ('',' ','۔','،'): q='’’';st=True
        elif pv not in ('',' ') and nx in ('',' ','۔','،',')',':','؟'): q='‘‘';st=False
        elif nxt.lstrip().startswith('('): q='‘‘';st=False
        elif x.rstrip()[-1:] in ('۔','؟','!'): q='‘‘';st=False
        elif x.rstrip()[-1:]==':' or x.rstrip().endswith(('کہ','ہیں','انہیں','ہے')): q='’’';st=True
        else:
            q='‘‘' if st else '’’';st=not st;rep.append('ambiguous quote alternated: '+ln[max(0,len(o)-25):len(o)+15])
        o+=q
    return o+parts[-1]
notes={}   # id -> text
def nid(txt):
    i=len(notes)+1;notes[i]=fix(txt);return i
MK=re.compile(r'\(([۰-۹]{1,3})\)')
def mark_section(ent,head,text,fns,heading_has_mark=False):
    """returns text with \x01id\x02 tokens (numbered mark) and \x03id\x02 tokens (unnumbered notes, put before the next mark)"""
    ids={f['number']:f['text'] for f in fns};N=len(fns)
    exp=2 if heading_has_mark else 1
    real=REAL.get((ent,head))
    out='';pos=0;pending=[];idx=-1;used=0
    allm=list(MK.finditer(text))
    pair=(real is None and N>0 and len(allm)==N and not heading_has_mark)   # as many marks as notes: pair them in order (the print may number across pages: (۲) for note 1)
    for m in allm:
        idx+=1;v=num(m.group(1))
        ok=False
        if pair: v=exp;ok=True
        elif real is not None: ok=idx in real and exp<=N
        else: ok=(exp<=v<=N and v not in (None,))
        if not ok: continue
        if real is not None: v=exp
        for k in range(exp,v):
            if k in ids: pending.append(nid(ids[k]));rep.append('SKIPPED mark %d (note unnumbered) in «%s | %s»'%(k,ent[:20],head[:25]))
        out+=text[pos:m.start()]+''.join('\x03%d\x02'%i for i in pending)+'\x01%d\x02'%nid(ids[v]);pending=[];pos=m.end();exp=v+1
    out+=text[pos:]
    rest=[nid(ids[k]) for k in range(exp,N+1) if k in ids]
    if rest or pending: rep.append('UNMARKED note(s) in «%s | %s»: %d'%(ent[:20],head[:25],len(rest)+len(pending)))
    if N and any(num(m.group(1))>N for m in allm) and not pair: rep.append('mark value above note count kept literal in «%s | %s»'%(ent[:20],head[:25]))
    if rest: out=out.rstrip('\n')+''.join('\x03%d\x02'%i for i in rest)
    return out,(N>0 and exp<=N and not rest),0
rows=[];secs=[]
def paras(t): return [p.strip() for p in t.split('\n') if p.strip()]
def flush(cur):
    if not cur: return
    txt='\n'.join(cur);lead=[];nt=[];k=[0]
    def lead_(m): lead.append(notes[int(m.group(1))]);return ''
    txt=re.sub('\x03(\\d+)\x02',lead_,txt)
    def mk(m):
        k[0]+=1;nt.append((k[0],notes[int(m.group(1))]));return '(%d)'%k[0]
    txt=re.sub('\x01(\\d+)\x02',mk,txt)
    f='\n'.join(lead+['(%d) %s'%(a,b) for a,b in nt])
    rows.append([txt,f])
def emit(pars):
    cur=[];size=0
    for p in pars:
        if size>3500 and not (len(cur)==1 and cur[0].startswith('§')) and not p.startswith('\x04'):
            flush(cur);cur=[];size=0
        if p.startswith('\x04'):   # section heading: start a new row when the current one is already long
            if size>1800: flush(cur);cur=[];size=0
            p=p[1:]
        cur.append(p);size+=len(p)
    flush(cur)
def sec(title): secs.append([title,len(rows)+1])
def front(title,heading,text,fns=None,secname=None,tail=''):
    t=fix(text);ps=paras(t)
    # drop the first line when it only repeats the heading
    for j in range(min(3,len(ps))):
        if ps[j].rstrip(':')==heading: ps.pop(j);break
    sec(secname or heading)
    if fns:
        t='\n'.join(ps);t,_,_=mark_section('', '',t,fns);ps=paras(t)
    emit(['§'+heading]+ps)
def arz(s): return s
SECHEAD_REPLACE=lambda h:h
def entry(e,part,vol):
    name=e['name'];sec(ud(e['number'])+'۔ '+re.sub(r'\s*\(.*$','',name) if False else ud(e['number'])+'۔ '+name)
    ps=['§'+fix(name)]
    for s in e['sections']:
        h=s['heading'];hm=bool(re.search(r'\([۰-۹]+\)\s*$',h))
        t=fix(s['text'])
        fns=sorted(s.get('footnotes',[]),key=lambda f:f['number'])
        hh=re.sub(r'\s*\(([۰-۹]+)\)\s*$','',h).rstrip(':')
        body=t.replace('بسم اللہ الرحمن الرحیم\n','',1) if False else t
        if fns and hm:   # the heading carries note 1 -> mark at the heading end
            ids=nid(fns[0]['text']);hp='\x04§'+fix(hh)+' \x01%d\x02'%ids
            fns2=fns[1:]
            # remaining notes are marked (۲)(۳)… in the text: renumber by shifting values
            ff=[dict(number=f['number']-1,text=f['text']) for f in fns2]
            def shift(m): return '(%s)'%ud(num(m.group(1))-1) if num(m.group(1))>=2 else m.group(0)
            body=MK.sub(shift,body)
            body,_,_=mark_section(name,h,body,ff)
        else:
            lab=re.sub(r'^\s*بسم اللہ الرحمن الرحیم\s*','',body).lstrip()
            hp=None if (lab.startswith(hh) or hh[:12] in lab[:30]) else '\x04§'+fix(hh)
            body,_,_=mark_section(name,h,body,fns)
        if hp: ps.append(hp)
        ps+=paras(body)
    emit(ps)
# ---------------- assemble
f1=V1['front_matter'];f2=V2['front_matter']
front('','انتساب',f1['intisaab'],secname='جلد اول: انتساب')
front('','خطبہ مسنونہ',f1['khutba_masnoona'],secname='خطبہ مسنونہ')
front('','حرف تمنا',f1['harf_e_tamanna'])
front('','مقدمہ',f1['muqaddima'])
front('','عرض ناشر',f1['arz_e_nashir'])
front('','گلستان حدیث کے مہکتے گلاب',f1['gulistan_e_hadith'])
p1,p2=V1['parts'];p2b,p3=V2['parts']
def title_page(txt,heading,secname=None):
    ps=paras(fix(txt));ps=[p for p in ps if p.rstrip(':')!=heading]
    sec(secname or heading);emit(['§'+heading]+ps)
title_page(f1['hissa_awwal_title'],'حصہ اول')
for e in p1['entries']: entry(e,1,1)
dp=p2['dibaacha']
sec('حصہ دوم اور اس کا دیباچہ')
tp=paras(fix(p2['title_page_text']));tp=[p for p in tp if p!='حصہ دوم']
dt=fix(dp['text']);dt,_,_=mark_section('','',dt,sorted(dp.get('footnotes',[]),key=lambda f:f['number']))
dps=paras(dt)
emit(['§حصہ دوم']+tp+['\x04§دیباچہ']+dps+[dp['author'],dp['date']])
for e in p2['entries']: entry(e,2,1)
sec('جلد دوم: تقریظ')
tq=[p for p in paras(fix(f2['taqriz']))];emit(['§تقریظ']+tq)
front('','گلستان حدیث کے مہکتے گلاب',f2['harf_e_tamanna'],secname='گلستان حدیث کے مہکتے گلاب (جلد دوم)')
kh=f2['khutba_masnuna']
front('','خطبہ مسنونہ',kh['text'],fns=sorted(kh.get('footnotes',[]),key=lambda f:f['number']),secname='خطبہ مسنونہ (جلد دوم)')
for e in p2b['entries']: entry(e,2,2)
mq=p3['muqaddima'];sec('حصہ سوم اور اس کا مقدمہ')
mt=fix(mq['text']);mt,_,_=mark_section('','',mt,sorted(mq.get('footnotes',[]),key=lambda f:f['number']))
mp=[p for p in paras(mt) if p.rstrip(':') not in('مقدمہ',)]
emit(['§حصہ سوم']+['\x04§مقدمہ']+mp)
for e in p3['entries']: entry(e,3,2)
assert not re.search('[\x01\x02\x03\x04]',''.join(r[0]+r[1] for r in rows)),'token left'
# ---------------- write
S=[]
for i,(t,a) in enumerate(secs):
    b=(secs[i+1][1]-1) if i+1<len(secs) else len(rows)
    S.append([i+1,t,a,b,''])
rows=[[i+1,r[0],'',{'fn':r[1]}] if r[1] else [i+1,r[0]] for i,r in enumerate(rows)]
def jd(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
for f in glob.glob(f'coll/{KEY}_*'): os.remove(f)
files=[];cur=[];size=0
def fl():
    global cur,size
    if not cur: return
    body='COLLDATA("%s","ur",%s)'%(KEY,jd(cur));h=hashlib.md5(body.encode()).hexdigest()[:6];name=f'{KEY}_ur_{len(files)+1}_{h}.js'
    open('coll/'+name,'w',encoding='utf-8').write(body)
    files.append([cur[0][0],cur[-1][0],name,len(body.encode()),hashlib.md5(body.encode()).hexdigest()[:10]]);cur=[];size=0
for r in rows:
    cur.append(r);size+=len(r[1])+(len(r[3]['fn']) if len(r)>3 else 0)
    if size>90000: fl()
fl()
entry_={"key":KEY,"ar":"تذكرة المحدثين (ترجمة أردية)","ur":"تذکرۃ المحدثین","en":"Tazkirat al-Muhaddithin (Urdu)",
"sub":{"ur":"گلستان حدیث کے مہکتے گلابوں کا ایمان افروز تحقیقی تذکرہ — ضیاء الدین اصلاحی","ar":"تذكرة المحدثين — ضياء الدين الإصلاحي: ترجمة المحدثين الكرام وخدماتهم","en":"Biographies of the great hadith masters — Ziauddin Islahi"},
"sections":S,"prose":True,"langs":["ur"],"files":{"ur":[[a,b,n] for a,b,n,_,_ in files]},"count":len(rows),"showpub":True,"pub":{"ur":"دار الابلاغ، لاہور","ar":"دار الابلاغ، لاهور","en":"Dar al-Ablagh, Lahore"}}
s=open('coll/index.js',encoding='utf-8').read()
A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);A=[e for e in A if e['key']!=KEY];A.append(entry_)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8'));o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
o['groups'].append({"id":"c_"+KEY,"k":"books","n":{"ur":entry_['ur'],"en":entry_['en'],"ar":entry_['ar']},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in files],"b":sum(x[3] for x in files)})
open('offline.json','w',encoding='utf-8').write(jd(o))
rep.append('rows %d, sections %d, notes %d'%(len(rows),len(S),len(notes)))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'report.txt'),'w',encoding='utf-8').write('\n'.join(rep))
print('\n'.join(rep[-4:]))
