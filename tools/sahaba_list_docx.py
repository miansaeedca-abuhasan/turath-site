# Word list: every Companion of the Talkhis narrator index with the number of his hadith, repeats counted once.
# "Repeat" = only the book's own field `rep` (symmetric links, connected groups); nothing is merged by guess.  usage: sahaba_list_docx.py <out.docx>
import json,glob,sys
from docx import Document
from docx.shared import Pt,RGBColor,Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
H={}
for f in glob.glob('data/h/*.js'):
    s=open(f,encoding='utf8').read()
    for r in json.loads(s[s.index(',[')+1:s.rindex(')')]):
        if r['num']>0:H[r['num']]=r
s=open('data/jrs.js',encoding='utf8').read();N=json.loads(s[s.index('(')+1:s.rindex(')')])['n']
P={n:n for n in H}
def f(x):
    while P[x]!=x:P[x]=P[P[x]];x=P[x]
    return x
for n,r in H.items():
    for m in r.get('rep') or []:P[f(n)]=f(m)
def run(p,t,size,bold=False,color=None):
    r=p.add_run(t);r.font.size=Pt(size);r.bold=bold
    if color:r.font.color.rgb=color
    rpr=r._r.get_or_add_rPr();rf=OxmlElement('w:rFonts')
    for a in('w:ascii','w:hAnsi','w:cs','w:eastAsia'):rf.set(qn(a),'Arial')
    rpr.insert(0,rf);rpr.append(OxmlElement('w:rtl'))
    sz=OxmlElement('w:szCs');sz.set(qn('w:val'),str(size*2));rpr.append(sz)
def para(doc,al,before=0,after=4):
    p=doc.add_paragraph();p._p.get_or_add_pPr().append(OxmlElement('w:bidi'));p.alignment=al
    p.paragraph_format.space_before=Pt(before);p.paragraph_format.space_after=Pt(after);return p
doc=Document();sec=doc.sections[0];sec.left_margin=sec.right_margin=Cm(2);sec.top_margin=sec.bottom_margin=Cm(2)
p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,0,4);run(p,'فہرست صحابہ کرام رضی اللہ عنہم',20,True,RGBColor(0x0B,0x5D,0x3B))
p=para(doc,WD_ALIGN_PARAGRAPH.CENTER,0,12);run(p,'رواۃ الجامع الکامل (تلخیص) — ہر صحابی کی احادیث کی تعداد، تکراری حدیث ایک شمار',12,False,RGBColor(0x55,0x55,0x55))
tot=0
for x in N:
    k=len({f(n) for n in x['h']});nm=x['nm']['ur'];tot+=k
    if 'نامعلوم' in nm:full=nm
    elif x['g']=='f':full='سیدہ '+nm+' رضی اللہ عنہا'
    else:full='سیدنا '+nm+' رضی اللہ عنہ'
    p=para(doc,WD_ALIGN_PARAGRAPH.LEFT,0,3);run(p,'%d- '%x['i'],14,True,RGBColor(0x9B,0x1C,0x1C));run(p,full+': ',14);run(p,str(k),14,True)
doc.save(sys.argv[1]);print(len(N),tot)
