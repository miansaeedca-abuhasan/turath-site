# Word list of hadith whose text matches NO cited reference and whose Talkhis text has no i'rab (read-only report; nothing in data/ is changed).
# per hadith: number, text, full Jami takhrij (red numbers red), then the closest VOCALIZED text of our own books with the matching words in blue + its reference.
# no repeats (book's own `rep` links). usage: unmatched_list_docx.py <out.docx> <work folder with jxall.json,H4.json,refs.json,single_done.json>
import json,re,sys,difflib,collections
from docx import Document
from docx.shared import Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
out,W=sys.argv[1],sys.argv[2]
H={h['num']:h for h in json.load(open(W+'/H4.json'))}
R=json.load(open(W+'/refs.json'));X=json.load(open(W+'/jxall.json'))
single=set(map(int,json.load(open(W+'/single_done.json'))))
RED=re.compile('([^]*)');MK='[-]'
hasred=lambda s:any(re.search(r'\d',x) for x in RED.findall(s or ''))
def dens(m):
    t=' '.join(m);l=len(re.findall('[ء-ي]',t));k=len(re.findall('[ً-ْ]',t));return k/max(l,1)
def nw(w):
    w=re.sub('[ً-ْٰـ]','',w);w=re.sub('[إأآٱ]','ا',w).replace('ى','ي').replace('ة','ه');return re.sub('[^ء-ي]','',w)
P={n:n for n in H}
def f(x):
    while P[x]!=x:P[x]=P[P[x]];x=P[x]
    return x
for n,h in H.items():
    for m in h['rep']:
        if m in P:P[f(n)]=f(m)
cand=[]
for n in sorted(H):
    h=H[n]
    if n<=2242 or n in single or hasred(h['takhrij']) or re.search('[]',h['takhrij']):continue
    if dens(h['matn'])>=0.25:continue
    if any(x.get('lafz') for x in R.get(str(n),[])):continue   # text matches a reference (red could not be placed automatically)
    cand.append(n)
seen={};keep=[]
for n in cand:
    c=f(n)
    if c in seen:seen[c].append(n);continue
    seen[c]=[n];keep.append(n)
print('no-i\'rab unmatched',len(cand),'after repeats',len(keep))
def rows_for(n):
    res=[]
    for x in R.get(str(n),[]):
        if x.get('n') is not None and x['key'] in X['rows'] and str(x['n']) in X['rows'][x['key']]:
            res.append((x['key'],x['n'],'%s (%s)'%(x['label'],x['number']),X['rows'][x['key']][str(x['n'])]))
    for b,r in X['jx'].get(str(n),[]):
        if b in X['rows'] and str(r) in X['rows'][b]:res.append((b,r,'%s (سطر %s)'%(X['books'].get(b,b),r),X['rows'][b][str(r)]))
    return res
def best(n):
    t=[nw(w) for w in ' '.join(H[n]['matn']).split()];t=[w for w in t if w]
    top=None
    for b,r,lab,txt in rows_for(n):
        ws=txt.split();sw=[nw(w) for w in ws]
        sm=difflib.SequenceMatcher(None,t,[w for w in sw if w],autojunk=False)
        ratio=sm.ratio()
        if top is None or ratio>top[0]:top=(ratio,lab,txt,sm)
    return top
doc=Document();st=doc.styles['Normal'];st.font.name='Traditional Arabic';st._element.rPr.rFonts.set(qn('w:eastAsia'),'Traditional Arabic')
sec=doc.sections[0]
def para(after=4):
    p=doc.add_paragraph();pf=p.paragraph_format;pf.space_after=Pt(after);pf.space_before=Pt(0)
    pPr=p._p.get_or_add_pPr();b=OxmlElement('w:bidi');pPr.append(b);p.alignment=WD_ALIGN_PARAGRAPH.LEFT;return p   # bidi + LEFT shows at the right
def run(p,text,size,color=None,bold=False):
    r=p.add_run(text);r.font.size=Pt(size);r.font.name='Traditional Arabic';r.bold=bold
    r._element.rPr.rFonts.set(qn('w:cs'),'Traditional Arabic');
    rt=OxmlElement('w:rtl');r._element.get_or_add_rPr().append(rt)
    if color:r.font.color.rgb=RGBColor(*color)
    return r
BLUE=(0x1F,0x4E,0xA8);RD=(0xC0,0,0);DK=(0x9B,0x1C,0x1C)
for n in keep:
    h=H[n];p=para(2);run(p,'%d -'%n,15,DK,True)
    if len(seen[f(n)])>1:run(p,'   (مکرر: %s)'%'، '.join(str(x) for x in seen[f(n)] if x!=n),11,(0x66,0x66,0x66))
    p=para();run(p,re.sub(MK,'',' '.join(h['matn'])),15)
    p=para();t=h['takhrij'];pos=0
    for m in re.finditer('([^]*)?',t):
        run(p,re.sub(MK,'',t[pos:m.start()]),13);run(p,m.group(1),13,RD);pos=m.end()
    run(p,re.sub(MK,'',t[pos:]),13)
    b=best(n)
    p=para()
    if b and b[0]>=0.3:
        ratio,lab,txt,sm=b;ws=txt.split();sw=[nw(w) for w in ws];idx=[i for i,w in enumerate(sw) if w]
        hit=set()
        tt=[nw(w) for w in ' '.join(h['matn']).split() if nw(w)]
        for a,bb,sz in sm.get_matching_blocks():
            for k in range(bb,bb+sz):hit.add(idx[k])
        run(p,'أقرب متن معرب: ',11,(0x55,0x55,0x55),True)
        for i,w in enumerate(ws):run(p,w+' ',15,BLUE if i in hit else None)
        p=para(10);run(p,'المصدر: '+lab+'   — مشابہت %d%%'%round(ratio*100),11,(0x55,0x55,0x55))
    else:
        run(p,'(ہماری کتابوں میں کوئی قریبی معرب متن نہیں ملا)',11,(0x55,0x55,0x55));para(10)
doc.save(out);print('saved',out)
