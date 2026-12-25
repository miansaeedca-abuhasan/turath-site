"""Clean a new English / French translation text: no leading printed-number marker, [volume/page] tags out,
a chapter heading before the marker becomes a § heading line (owner rule 24-12-2026: a row never starts with its own «N -»),
trailing «Reference: …» / «Référence : …» lines of the source edition removed."""
import re
PG=re.compile(r'\[(?:p\.\s*)?\d+\s*/\s*\d+\]\s*')
NUM=r'(?:\d+(?:\s*bis)?(?:/\d+)?(?:\s*\([^)]{1,12}\))?|\d+[a-zA-Z]{1,2})'
HSTART=re.compile(r'^(?:'+NUM+r'\s*[.\-–]\s*)?(?:chapter|book|section|kitab|bab|chapitre|livre|partie)\b',re.I)
MARK=re.compile(r'[.:!)\]]\s+\(?'+NUM+r'\)?\s*[-–]\s+(?=\S)')
LEAD=re.compile(r'^\s*(?:(?:\('+NUM+r'\)|'+NUM+r'\s*[-–]|\['+NUM+r'\s*[-–]\]|\d{1,6}\.{1,4}(?=\s+\S))\s*)+')
REF=re.compile(r'\n?\s*R[ée]f[ée]rence\s*:[^\n]*\s*$',re.I)
def _pg(t):
    while PG.match(t.lstrip()): t=PG.sub('',t.lstrip(),count=1)
    return re.sub(r' ?\[(?:p\.\s*)?\d+\s*/\s*\d+\] ?',' ',t)
def _hn(h):
    return re.sub(r'^\s*(?:(?:\('+NUM+r'\)|'+NUM+r'\s*[-–.])\s*)+','',h).strip()
def clean(t):
    t=REF.sub('',_pg(t.strip())).strip()
    if '\n' in t[:400] and HSTART.match(LEAD.sub('',t.split('\n',1)[0],count=1)) and len(t.split('\n',1)[0])<400:
        h,r=t.split('\n',1);return '§'+_hn(h)+'\n'+clean(r)
    if HSTART.match(t) or HSTART.match(LEAD.sub('',t,count=1)):
        m=MARK.search(t[:900])
        if m:
            head=t[:m.start()+1].strip();rest=t[m.end():].strip()
            if len(head)<800 and rest:return '§'+_hn(head)+'\n'+rest
    t2=LEAD.sub('',t,count=1).strip()
    m=MARK.search(t2[:320])
    if m and not re.search(r'narrat|inform|rapport|said|dit\b|nous a|raconté|reported|\bfrom\b|d.après',t2[:m.start()],re.I) and len(t2[m.end():])>20:
        return '§'+_hn(t2[:m.start()+1])+'\n'+t2[m.end():].strip()
    return t2 if t2 else t
