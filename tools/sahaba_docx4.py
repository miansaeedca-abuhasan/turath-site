# Word file of ALL hadith of one Companion (narrator index of Talkhis al-Jami al-Kamil), no repeats:
# kitab -> bab -> number, Arabic text, takhrij (the reference the text is taken from is red).  usage: sahaba_docx.py <narrator index 1..> <out.docx>
import json,glob,re,sys,collections
from docx import Document
from docx.shared import Pt,RGBColor,Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
idx=int(sys.argv[1]);out=sys.argv[2];WORK=sys.argv[3]   # WORK = folder holding jxall.json (node tools: row texts + Jami cross refs) and jstruct.json
H={}
for f in glob.glob('data/h/*.js'):
    s=open(f,encoding='utf8').read()
    for r in json.loads(s[s.index(',[')+1:s.rindex(')')]):
        if r['num']>0:H[r['num']]=r
s=open('data/jrs.js',encoding='utf8').read();J=json.loads(s[s.index('(')+1:s.rindex(')')])
N=[x for x in J['n'] if int(x['i'])==idx][0];nums=sorted(N['h'])
# no repeats: a hadith repeated in several babs (field rep) is kept once, at its first number
# repeats = ONLY the book's own `rep` links (connected groups); nothing is merged by text or by guess
P={n:n for n in H}
def _f(x):
    while P[x]!=x:P[x]=P[P[x]];x=P[x]
    return x
for n,r in H.items():
    for m in r.get('rep') or []:P[_f(n)]=_f(m)
GRP={}
for n in H:GRP.setdefault(_f(n),[]).append(n)
seen=set();keep=[];dup=0
for n in nums:
    c=_f(n)
    if c in seen:dup+=1;continue
    seen.add(c);keep.append(n)
FONT='Traditional Arabic'
import pickle,unicodedata
X=json.load(open(WORK+'/jxall.json'));FA,FU=pickle.load(open(WORK+'/full.pkl','rb'))
for _b,_r in X['rows'].items():
    if _b not in FA:FA[_b]={int(k):v for k,v in _r.items()}
NM={'البخاري':'bukhari','بخاري':'bukhari','مسلم':'muslim','داود':'abudawud','الترمذي':'tirmidhi','النسائي':'nasai','ماجه':'ibnmajah','مالك':'malik','أحمد':'ahmad','حبان':'ibnhibban','خزيمة':'ibnkhuzaymah','الدارمي':'darimi','الحاكم':'hakim','الكبرى':'kubranasai','المفرد':None,'يعلى':'sh12520','البزار':'bazzar','الطيالسي':'tayalisi','الحميدي':'humaydi','شيبة':'sh9944','الرزاق':'abdrazzaq','راهويه':'sh13159'}
PREF=['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik','ahmad','ibnhibban','ibnkhuzaymah','darimi','hakim']
def red_book(t):
    m=re.search(r'([^\s\ue000-\ue009،]+)\s*\ue000\(',t) or re.search(r'رواه\s+(?:الإمام\s+)?([^\s\ue000-\ue009،(]+(?:\s+[^\s\ue000-\ue009،(]+)?)\s*\(',t)
    if not m:return None,None
    nm=re.sub('^و','',m.group(1).split()[-1]);return NM.get(nm),nm

def norm(t):
    t=re.sub('[\ue000-\uf8ff\u200e\u200f\u202a-\u202e\u2060-\u2069]','',t)
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t)
    t=t.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    return re.sub('[^\u0621-\u064a ]',' ',t)
def mtext(h):
    t=' '.join(x for x in h['matn'] if x)
    t=re.sub('[\ue000-\uf8ff]','',t)
    t=re.split(r'\.\.\.|…',t)[0]
    t=re.split(r'وَ?فِي رِوَايَةٍ|وَفِي لَفْظٍ|وَلَفْظُ',t)[0]
    return t
def tailkey(h):
    w=norm(mtext(h)).split()
    if w and w[-1] in('الحديث','الاية'):w=w[:-1]
    return ' '.join(w[-4:]) if len(w)>=4 else ' '.join(w)
def headkey(h):
    w=norm(mtext(h)).split()
    for i,x in enumerate(w[:20]):
        if x=='وسلم' and len(w)>i+4:return ' '.join(w[i+1:i+5])
    return ' '.join(w[:4])
def locate(row,key,start=False):
    """position (in the original text) right after the last matn words, or None"""
    # map normalised index back by walking characters
    out=[];pos=[]
    for i,ch in enumerate(row):
        c=norm(ch)
        if c=='' :continue
        for cc in c:out.append(cc);pos.append(i)
    flat=''.join(out)
    flat2=re.sub(' +',' ',flat)
    # build compact map
    comp=[];cp=[];prev=' '
    for ch,p in zip(flat,pos):
        if ch==' ' and prev==' ':continue
        comp.append(ch);cp.append(p);prev=ch
    comp=''.join(comp);k=re.sub(' +',' ',key).strip()
    j=comp.find(k)
    if j<0:return None
    if start:return cp[j]
    e=cp[min(j+len(k)-1,len(cp)-1)]+1
    while e<len(row) and not re.match('[0-9\u0621-\u064a]',row[e]) and not re.match('[\u0660-\u0669\u06f0-\u06f9]',row[e]) and row[e]!='(' and row[e]!='[':e+=1
    return e
def source(n,h):
    key=tailkey(h);cand=X['jx'].get(str(n),[]);rk,_=red_book(h['tks']);rn=re.search(r'\ue000\((\d+)',h['tks']);rn=int(rn.group(1)) if rn else None
    order=[]
    for k in ([rk] if rk else [])+PREF:
        for c in cand:
            if c[0]==k and c not in order:order.append(c)
    for c in cand:
        if c not in order:order.append(c)
    res=[]
    for bk,row in order:
        for d in (0,1,-1,2,-2,3):
            r=int(row)+d;t=FA.get(bk,{}).get(r)
            if not t:continue
            e=locate(t,key)
            if e is not None:
                res.append((bk,r,t[:e].strip(),t[e:].strip(),('row shifted %+d'%d if d else '')));break
    if not res:
        hk=headkey(h)
        for bk,row in order:
            for d in (0,1,-1,2,-2,3):
                r=int(row)+d;t=FA.get(bk,{}).get(r)
                if t and locate(t,hk) is not None:
                    res.append((bk,r,t,'',('row shifted %+d '%d if d else '')+'matched by beginning only'));break
    return res
GEN={'أبو هريرة':'أبي هريرة'}
SAW=lambda t:t.replace('ﷺ','صلى الله عليه وسلم')
RED=RGBColor(0xC0,0,0)
def setfont(run,size,bold=False,color=None):
    run.font.size=Pt(size);run.bold=bold
    if color is not None:run.font.color.rgb=color
    rpr=run._r.get_or_add_rPr();rf=rpr.find(qn('w:rFonts'))
    if rf is None:rf=OxmlElement('w:rFonts');rpr.insert(0,rf)
    for a in('w:ascii','w:hAnsi','w:cs','w:eastAsia'):rf.set(qn(a),FONT)
    for tag in('w:rtl',):
        e=OxmlElement(tag);rpr.append(e)
    szcs=OxmlElement('w:szCs');szcs.set(qn('w:val'),str(int(size*2)));rpr.append(szcs)
    if bold:
        b=OxmlElement('w:bCs');rpr.append(b)
def para(doc,align=WD_ALIGN_PARAGRAPH.LEFT,before=0,after=6,keep_next=False):
    p=doc.add_paragraph();pPr=p._p.get_or_add_pPr();bd=OxmlElement('w:bidi');pPr.append(bd)
    p.alignment=align  # with bidi, RIGHT-aligned text starts at the right
    p.paragraph_format.space_before=Pt(before);p.paragraph_format.space_after=Pt(after);p.paragraph_format.keep_with_next=keep_next
    return p
LNK={'bukhari':'البخاري','muslim':'مسلم','ahmad':'أحمد','abudawud':'أبو داود','nasai':'النسائي','tirmidhi':'الترمذي','ibnmajah':'ابن ماجه'}
def marked(p,text,size,base=None,hl=RED):
    # .. = red part; other private-use marks are dropped
    text=re.sub('\ue010([^\ue011]*)\ue011',lambda m:' '+LNK.get(m.group(1),m.group(1))+' ',text)
    text=re.sub('[\ue002-\ue009]','',text);red=False
    for part in re.split('([])',text):
        if part=='':red=True;continue
        if part=='':red=False;continue
        if not part:continue
        part=part.replace('',' صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ ' if False else ' صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ ')
        r=p.add_run(part);setfont(r,size,False,hl if red else base)

UMAP=str.maketrans({'ک':'ك','ی':'ي','ے':'ي','ہ':'ه','ھ':'ه','ٹ':'ت','ڈ':'د','ڑ':'ر','گ':'ك','پ':'ب','چ':'ج','ں':'ن','ۃ':'ه','ؤ':'و','ئ':'ي','ۓ':'ي','ۂ':'ه','ث':'ت','ذ':'د','ز':'ر','ظ':'ط','ض':'ص','ص':'س','ذ':'د','ح':'ه','خ':'ه','غ':'ع','ق':'ك','ط':'ت'})
def skel(w):
    w=norm(w).translate(UMAP)
    w=re.sub('^ال','',w)
    return re.sub('[اويء ]','',w)
def ucut(ut,tail,kept):
    """cut the Urdu before the sentence that translates the removed Arabic tail (found by a name of the tail)"""
    if len(norm(tail).replace(' ',''))<12:return ut,''
    kw={skel(w) for w in norm(kept).split()}
    names=[]
    for w in norm(tail).split()[:8]:
        w2=re.sub('^و','',w);s_=skel(w2)
        if len(s_)>=3 and s_ not in kw and w2 not in('رواه','تابعه','قال','حديث','عن','ثم','مثله','نحوه','بمثله'):names.append(s_)
    sents=re.split(r'(?<=۔)\s+',ut)
    for i,se in enumerate(sents):
        sk={skel(w) for w in norm(se).split()}
        if i>0 and any(nm in sk for nm in names):return ' '.join(sents[:i]),'urdu cut by name'
    return ut,'urdu not cut: tail unmatched'
def urdu(res):
    for bk,r,kept,tail,why in res:
        for d in (0,-1):
            ut=FU.get(bk,{}).get(r+d)
            if ut:
                ut=re.sub('[-]','',ut)
                ut=re.sub(r'<[^<>]*(?:tanzil|ten\.liznat|ptth)[^<>]*>','',ut,flags=re.I)
                ut=re.sub(r'""\s*([^"]*?)\s*""',lambda m:'’’'+m.group(1)+'‘‘',ut)
                ut=ut.replace('""','’’').replace('"','’’')
                ut=re.sub(r' {2,}',' ',ut)
                ut=re.split(r'باب\s*:\s*\d+',ut)[0].strip()
                ut=re.sub(r'\s+([۔،؟!:])',r'\1',ut);ut=re.sub(r'\(\s+','(',ut);ut=re.sub(r'\s+\)',')',ut)
                note=''
                if tail:ut,note=ucut(ut,tail,kept)
                return ut,bk,(('urdu row %+d '%d if d else '')+note).strip()
    return None,None,''
UFONT='Jameel Noori Nastaleeq'
doc=Document()
sec=doc.sections[0];sec.page_width=Cm(21);sec.page_height=Cm(29.7)
for m in('left_margin','right_margin'):setattr(sec,m,Cm(2))
sec.top_margin=Cm(2);sec.bottom_margin=Cm(2)
st=doc.styles['Normal'];st.font.name=FONT;st.font.size=Pt(18)
name=N['nm']['ar']
p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,0,4);r=p.add_run('أحاديث سيدنا %s رضي الله عنه'%GEN.get(name,name) if idx not in(3,19) else 'أحاديث السيدة %s رضي الله عنها'%name);setfont(r,22,True,RGBColor(0x0B,0x5D,0x3B))
keep.sort(key=lambda n:(H[n]['part_no'],H[n]['group_no'],H[n]['chapter_no'],n))
p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,0,14);r=p.add_run('من «تلخيص الجامع الكامل» — عدد الأحاديث بلا تكرار: %d'%len(keep));setfont(r,14,False,RGBColor(0x55,0x55,0x55))
DUR=re.compile('(صَ?لَّ?ى اللَّ?هُ عَ?لَ?يْ?هِ وَ?سَ?لَّ?مَ?)')
def body(p,text):
    red=False
    for seg in re.split('([\ue000\ue001])',text):
        if seg=='\ue000':red=True;continue
        if seg=='\ue001':red=False;continue
        for part in DUR.split(seg):
            if not part:continue
            r=p.add_run(part);setfont(r,15,False,RED if (red or DUR.fullmatch(part)) else None)
AD=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')
lastp=lastg=lastc=None;fall=collections.Counter();flag=[]
for n in keep:
    h=H[n];pk=h['part_no'];gk=(pk,h['group_no']);ck=(pk,h['group_no'],h['chapter_no'])
    if pk!=lastp:
        p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,16,6,True);r=p.add_run(h['part_ar']);setfont(r,22,True,RGBColor(0x1F,0x3A,0x93));lastp=pk;lastg=lastc=None
    if gk!=lastg and h['group_ar']:
        p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,8,4,True);r=p.add_run(h['group_ar']);setfont(r,19,True,RGBColor(0x7A,0x4B,0x00));lastg=gk;lastc=None
    if ck!=lastc:
        t=SAW(h['chapter_ar']);cn=h['chapter_no']
        p=para(doc,WD_ALIGN_PARAGRAPH.LEFT,10,4,True);r=p.add_run(('%s- '%str(cn).translate(AD) if cn else '')+t);setfont(r,20,True,RGBColor(0x0B,0x5D,0x3B));lastc=ck
    res=source(n,h)
    if res:
        bk,row,kept,tail,why=res[0];fall[bk]+=1
        if why:flag.append((n,why+' '+bk))
        if tail:flag.append((n,'arabic tail removed after matn end'))
        txt=kept
        ms=[m for m in h['matn'] if m];tm='\n'.join(ms)
        w=norm(mtext(h)).split();st_=None
        for cand in res:
            for L in (4,3,2):
                if st_ is None and len(w)>=L:st_=locate(cand[2],' '.join(w[:L]),True)
            if st_ is not None:kept=cand[2];res=[cand]+[x for x in res if x is not cand];break
        if st_ is not None:
            txt=kept[:st_].strip()+(' ' if kept[:st_].strip() else '')+tm
        else:
            txt=tm;flag.append((n,'sanad not joined: matn start not found in source'))
    else:
        ms=[m for m in h['matn'] if m];txt='\n'.join(ms);flag.append((n,'NO VERIFIED SOURCE: Talkhis text only'));fall[None]+=1;tail=''
    if not re.search('\\(',h['tks']):flag.append((n,'takhrij has no red number'))
    txt=re.sub('[\u200e\u200f\u202a-\u202e]','',txt)
    txt=re.sub('["“”«»]','',txt)
    txt=re.sub('(\ue001)(\\s*\\[[^\\]]*\\])',lambda m:m.group(2)+m.group(1),txt)
    lines=[x for x in re.sub('[\ue002-\ue009]','',txt).split('\n') if x.strip()]
    reps=sorted(m for m in GRP[_f(n)] if m!=n)
    p=para(doc,WD_ALIGN_PARAGRAPH.JUSTIFY,2,2,True)
    r=p.add_run('%d - '%n);setfont(r,15,True,RGBColor(0x9B,0x1C,0x1C))
    body(p,lines[0])
    for m in lines[1:]:
        q=para(doc,WD_ALIGN_PARAGRAPH.JUSTIFY,0,2,True);body(q,m);p=q
    if reps:
        r=p.add_run(' ('+'، '.join(str(x) for x in reps)+').');setfont(r,15,False,RGBColor(0x55,0x55,0x55))
    t=para(doc,WD_ALIGN_PARAGRAPH.LEFT,0,4)
    marked(t,h['tks'],13,RGBColor(0,0,0))
    ut,uk,un=urdu(res) if res else (None,None,'')
    if ut:
        q=para(doc,WD_ALIGN_PARAGRAPH.JUSTIFY,0,2,False)
        r=q.add_run(ut);setfont(r,15,False,RGBColor(0x1F,0x2A,0x44))
        rf=r._r.get_or_add_rPr().find(qn('w:rFonts'))
        for a_ in('w:ascii','w:hAnsi','w:cs','w:eastAsia'):rf.set(qn(a_),UFONT)
        if un:flag.append((n,un))
        if uk!=res[0][0]:flag.append((n,'urdu from '+uk))
    else:flag.append((n,'NO URDU'))
    para(doc,WD_ALIGN_PARAGRAPH.LEFT,0,8)
doc.save(out)
print(N['nm']['ur'],'listed',len(nums),'kept',len(keep),'repeats removed',dup)
print('source books',dict(fall));
c=collections.Counter(x[1].split(' ')[0]+' '+x[1].split(' ')[1] if ' ' in x[1] else x[1] for x in flag);print(c.most_common(12))
json.dump(flag,open(out+'.flags.json','w'))
