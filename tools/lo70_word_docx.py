#!/usr/bin/env python3
"""Read-only: hadith 1-2242 without a red reference number on the site, shown with the owner's Word file takhrij (red number marked) beside the site takhrij.
usage: lo70_word_docx.py out.docx work_dir(word_red.json,H5.json,nored.json)"""
import sys,json,re
from docx import Document
from docx.shared import Pt,RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
out,wd=sys.argv[1:3]
W=json.load(open(wd+'/word_red.json'));H={h['num']:h for h in json.load(open(wd+'/H5.json'))}
lo=[n for n in json.load(open(wd+'/nored.json')) if n<=2242]
d=Document()
def para():
    p=d.add_paragraph();p._p.get_or_add_pPr().append(OxmlElement('w:bidi'));return p
def run(p,t,sz=13,col=None,bold=False):
    r=p.add_run(t);r.font.size=Pt(sz);r.bold=bold;r.font.name='Traditional Arabic'
    r._r.get_or_add_rPr().append(OxmlElement('w:rtl'));r._r.rPr.rFonts.set(qn('w:cs'),'Traditional Arabic')
    if col:r.font.color.rgb=RGBColor.from_string(col)
def site(p,t):
    for s in re.split('([^]*)',re.sub('[-]','',t)):
        if s.startswith(''):run(p,s.strip(''),13,'C00000',True)
        elif s:run(p,s,13)
for n in lo:
    w=W[str(n)];h=H[n]
    reds=[]
    for r in w['red']:
        m=re.search(r'\((\d[\d،, :/]*)\)',r)
        if m:reds.append(m.group(0))
    p=para();run(p,str(n),15,'8B0000',True)
    p=para();run(p,'ورڈ فائل میں سرخ نمبر: ',12,'555555',True);run(p,' ، '.join(reds) if reds else 'کوئی سرخ نمبر نہیں',13,'C00000' if reds else '777777',True)
    p=para();run(p,'ورڈ فائل کی تخریج: ',12,'555555',True)
    for t in w['txt']:
        if re.match(r'\s*(صحيح|حسن|متفق|ضعيف|رواه|ورواه|وأخرجه|أخرجه|وأورده|إلا|وفيه|وقد|وهو|ومثاله)',t):
            p=para()
            for s in re.split(r'(\(\d[\d،, :/]*\))',t[:700]):
                run(p,s,13,'C00000' if s in reds else None,s in reds)
    p=para();run(p,'لائیو سائٹ پر مکمل تخریج: ',12,'555555',True);site(p,h['takhrij'])
    p=para();run(p,'لائیو سائٹ پر مختصر تخریج: ',12,'555555',True);site(p,h['tks'])
    d.add_paragraph('─'*30)
d.save(out);print(len(lo))
