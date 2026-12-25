"""Clean a Roman-Urdu / Tamil / Indonesian hadith text of the owner's files (25-12-2026): page tags out, a leading printed number out,
the kitab/bab line before the narration becomes a «§» heading line. Never changes words. Same rules as ncl.py (English/French)."""
import re,sys
sys.path.insert(0,'tools/addbook/newlang');import ncl
WORD=r'(?:பக்கம்|halaman|hlm\.?|safha|page|p\.)'
TAGS=[re.compile(r'\[\s*தொகுதி\s*\d+\s*,\s*பக்கம்\s*:?\s*\d+\s*\]\s*'),   # [volume 1, page 149]
      re.compile(r'\[\s*(?:jilid|jild|volume)\s*\d+\s*,\s*'+WORD+r'\s*:?\s*\d+\s*\]\s*',re.I),
      re.compile(r'\[\s*'+WORD+r'\s*:?\s*\d+(?:\s*/\s*\d+)?\s*\]\s*',re.I),
      re.compile(r'\[\s*\d+\s*/\s*\d+\s*\]\s*')]
HEAD={'tr':r'(?!x)x','de':r'(?!x)x','bs':r'(?!x)x','ta':'அத்தியாயம்','id':r'(?:Kitab|Bab)\b:?','rur':r'(?:Kitab|Bab)\b:?'}
def tags(t):
    for r in TAGS: t=r.sub(' ',t)
    return re.sub(r'[ \t]{2,}',' ',t).replace(' \n','\n').strip()
LEADNUM=re.compile(r'^\s*\[\s*\d{1,6}\s*\]\s*')
def clean(t,L):
    t=tags((t or '').strip())
    t=LEADNUM.sub('',t,count=1)
    t=ncl.LEAD.sub('',t,count=1).strip() if re.match(r'^\s*(?:\d{1,6}\s*[-–]\s|\(\d{1,6}\)\s)',t) else t
    m=re.match(r'^('+HEAD[L]+r')[:\s]*',t)
    if m and (L=='ta' or t.startswith(('Kitab','Bab'))):
        rest=t   # the heading keeps the source's own first word (Kitab / Bab / அத்தியாயம்)
        if '\n' in rest[:300]:
            h,b=rest.split('\n',1);h=h.strip()
            if h and b.strip(): return '§'+h+'\n'+b.strip()
        elif L=='ta':
            k=re.search(r'(?<=[^\d])\.\s+(?=\S)',rest[:200])
            if k and rest[k.end():].strip(): return '§'+rest[:k.start()].strip()+'\n'+rest[k.end():].strip()
        elif L in('id','rur'):
            k=re.search(r'(?<=\w)\.\s+(?=[A-Z])',rest[:220])
            if m.group(1).startswith('Bab') and k and rest[k.end():].strip(): return '§'+rest[:k.start()].strip()+'\n'+rest[k.end():].strip()
    return t
