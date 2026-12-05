#!/usr/bin/env python3
"""Read-only list: hadith (n>2242) whose red reference of the FULL takhrij is absent from the short (Talkhis) takhrij.
usage: tks_vs_full_docx.py out.docx H5.json miss.json"""
import sys,json,re
from docx import Document
from docx.shared import Pt,RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
out,hp,mp=sys.argv[1:4]
H={h['num']:h for h in json.load(open(hp))}
miss=[m for m in json.load(open(mp)) if m[0]>2242]
d=Document()
def para(rt=True):
    p=d.add_paragraph();pPr=p._p.get_or_add_pPr();b=OxmlElement('w:bidi');pPr.append(b);return p
def run(p,t,sz=14,col=None,bold=False):
    r=p.add_run(t);r.font.size=Pt(sz);r.bold=bold;r.font.name='Traditional Arabic'
    r._r.get_or_add_rPr().append(OxmlElement('w:rtl'))
    r._r.rPr.rFonts.set(qn('w:cs'),'Traditional Arabic')
    if col:r.font.color.rgb=RGBColor.from_string(col)
def full(p,t):
    for seg in re.split('([^]*)',re.sub('[-]','',t)):
        if seg.startswith(''):run(p,seg.strip(''),13,'C00000',True)
        elif seg:run(p,seg,13)
for n,f in miss:
    h=H[n];p=para();run(p,str(n),15,'8B0000',True)
    p=para();run(p,'تخریج (مکمل الجامع الکامل):  ',12,'555555',True);full(p,h['takhrij'])
    p=para();run(p,'مختصر تخریج (تلخیص):  ',12,'555555',True);run(p,re.sub('[-]','',h['tks']),13)
    p=para();run(p,'سرخ حوالے کا نمبر مختصر تخریج میں نہیں ملا: '+f,12,'1F4EA8')
    d.add_paragraph('─'*30)
d.save(out);print(len(miss))
