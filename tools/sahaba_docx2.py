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
X=json.load(open(WORK+'/jxall.json'));JS=json.load(open(WORK+'/jstruct.json'))
BAB={}
for ki,k in enumerate(JS):
    for bi,b in enumerate(k[2]):
        for n in b[2]:BAB.setdefault(n,(ki,bi))
NM={'البخاري':'bukhari','بخاري':'bukhari','مسلم':'muslim','داود':'abudawud','الترمذي':'tirmidhi','النسائي':'nasai','ماجه':'ibnmajah','مالك':'malik','أحمد':'ahmad','حبان':'ibnhibban','خزيمة':'ibnkhuzaymah','الدارمي':'darimi','الحاكم':'hakim','الكبرى':'kubranasai','المفرد':None,'يعلى':'sh12520','البزار':'bazzar','الطيالسي':'tayalisi','الحميدي':'humaydi','شيبة':'sh9944','الرزاق':'abdrazzaq','راهويه':'sh13159'}
PREF=['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik','ahmad','ibnhibban','ibnkhuzaymah','darimi','hakim']
def red_book(t):
    m=re.search(r'([^\s\ue000-\ue009،]+)\s*\ue000\(',t) or re.search(r'رواه\s+(?:الإمام\s+)?([^\s\ue000-\ue009،(]+(?:\s+[^\s\ue000-\ue009،(]+)?)\s*\(',t)
    if not m:return None,None
    nm=re.sub('^و','',m.group(1).split()[-1]);return NM.get(nm),nm
def source(n,h):
    cand=X['jx'].get(str(n),[]);key,nm=red_book(h['tks']);reason=''
    rn=re.search(r'\ue000\((\d+)',h['tks']) or re.search(r'\((\d+)',h['tks']);rn=int(rn.group(1)) if rn else None
    pick=[c for c in cand if c[0]==key] if key else []
    if not pick:
        for k in PREF:
            pick=[c for c in cand if c[0]==k]
            if pick:reason='book by preference';break
    if not pick and cand:pick=cand[:1];reason='first available book'
    if not pick:
        v=h.get('voc')
        if v and v[0] in X['rows'] and str(v[1]) in X['rows'][v[0]]:return v[0],X['rows'][v[0]][str(v[1])],'owner i\'rab link'
        return None,None,'no source row'
    row=[c for c in pick if str(c[1])==str(rn)]
    for r in row+pick:
        tx=X['rows'].get(r[0],{}).get(str(r[1]))
        if tx:return r[0],tx,reason
    v=h.get('voc')
    if v and v[0] in X['rows'] and str(v[1]) in X['rows'][v[0]]:return v[0],X['rows'][v[0]][str(v[1])],'owner i\'rab link'
    return None,None,'no source row'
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
PRI=['abudawud','tirmidhi','nasai','ibnmajah','malik','darimi','shamail','bukhari','muslim']
def urdu(n,key,txt):
    U=X.get('ur',{})
    cand=X['jx'].get(str(n),[])
    # same source row first
    for c in cand:
        if c[0]==key and str(c[1]) in U.get(key,{}) and txt is not None and X['rows'][key].get(str(c[1]))==txt:return U[key][str(c[1])],key
    for k in PRI:
        for c in cand:
            if c[0]==k and str(c[1]) in U.get(k,{}):return U[k][str(c[1])],k
    return None,None
def uclean(t):
    out=[]
    for l in re.sub('[\ue000-\uf8ff]','',t).split('\n'):
        l=l.strip()
        if not l or l.startswith('§'):continue
        out.append(l)
    return out
UFONT='Jameel Noori Nastaleeq'
doc=Document()
sec=doc.sections[0];sec.page_width=Cm(21);sec.page_height=Cm(29.7)
for m in('left_margin','right_margin'):setattr(sec,m,Cm(2))
sec.top_margin=Cm(2);sec.bottom_margin=Cm(2)
st=doc.styles['Normal'];st.font.name=FONT;st.font.size=Pt(18)
st=doc.styles['Normal'];st.font.name=FONT;st.font.size=Pt(18)
name=N['nm']['ar']
p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,0,4);r=p.add_run('أحاديث سيدنا %s رضي الله عنه'%GEN.get(name,name) if idx not in(3,19) else 'أحاديث السيدة %s رضي الله عنها'%name);setfont(r,22,True,RGBColor(0x0B,0x5D,0x3B))
keep.sort(key=lambda n:(BAB[n][0],BAB[n][1],n))
p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,0,14);r=p.add_run('من «الجامع الكامل» — عدد الأحاديث بلا تكرار: %d'%len(keep));setfont(r,14,False,RGBColor(0x55,0x55,0x55))
DUR=re.compile('(صَ?لَّ?ى اللَّ?هُ عَ?لَ?يْ?هِ وَ?سَ?لَّ?مَ?)')
def body(p,text):
    text=re.sub('[\ue002\ue003]','',text)
    for part in DUR.split(text):
        if not part:continue
        r=p.add_run(part);setfont(r,15,False,RED if DUR.fullmatch(part) else None)
def tkred(t):
    if not re.search('\ue000\\(',t):t=re.sub(r'\((\d[^)]*)\)',lambda m:'\ue000('+m.group(1)+')\ue001',t,count=1)
    return t
lastk=lastb=None;fall=collections.Counter();flag=[]
for n in keep:
    h=H[n];ki,bi=BAB[n];kt=JS[ki];bt=kt[2][bi]
    if ki!=lastk:
        p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,16,6,True);r=p.add_run(kt[1]);setfont(r,22,True,RGBColor(0x1F,0x3A,0x93));lastk=ki;lastb=None
    if (ki,bi)!=lastb:
        p=para(doc,WD_ALIGN_PARAGRAPH.LEFT,10,4,True);r=p.add_run(SAW(bt[1]));setfont(r,20,True,RGBColor(0x0B,0x5D,0x3B));lastb=(ki,bi)
    key,txt,why=source(n,h)
    if txt is None:
        ms=[m for m in h['matn'] if m];txt='\n'.join(ms);flag.append((n,'Talkhis text (no source row)'))
    elif why:flag.append((n,why+' '+key))
    fall[key]+=1
    if not re.search('\ue000\\(',h['tks']):flag.append((n,'takhrij has no red number'))
    lines=[x for x in re.sub('[\ue000-\uf8ff]','',txt).split('\n') if x.strip()]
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
    ut,uk=urdu(n,key,txt)
    if ut:
        FN=FONT
        for i,l in enumerate(uclean(ut)):
            q=para(doc,WD_ALIGN_PARAGRAPH.JUSTIFY,0,2 if i else 2,False)
            r=q.add_run(l);setfont(r,15,False,RGBColor(0x1F,0x2A,0x44))
            rf=r._r.get_or_add_rPr().find(qn('w:rFonts'))
            for a_ in('w:ascii','w:hAnsi','w:cs','w:eastAsia'):rf.set(qn(a_),UFONT)
        if uk!=key:flag.append((n,'urdu from '+uk))
        para(doc,WD_ALIGN_PARAGRAPH.LEFT,0,8)
    else:
        flag.append((n,'NO URDU'));para(doc,WD_ALIGN_PARAGRAPH.LEFT,0,8)
doc.save(out)
print(N['nm']['ur'],'listed',len(nums),'kept',len(keep),'repeats removed',dup)
print('source books',dict(fall));print('flags',len(flag),flag[:12])
json.dump(flag,open(out+'.flags.json','w'))
