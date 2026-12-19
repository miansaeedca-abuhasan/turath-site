"""epsrc.py: entries of owner's EPUBs (extracted in /tmp/ep6). load(key)-> list of (page_label, text) per file; sifat(): entries of Sifat al-Safwa"""
import zipfile,re,html,glob
def pages(k):
    e=zipfile.ZipFile(glob.glob('/tmp/ep6/*/%s.epub'%k)[0])
    fs=sorted((f for f in e.namelist() if f.endswith(('.xhtml','.html')) and '/text/' in f),key=lambda f:[int(x) for x in re.findall(r'\d+',f.split('/')[-1])])
    for f in fs:
        t=e.read(f).decode('utf8','ignore');t=re.sub(r'<[^>]+>','\n',t);t=html.unescape(t)
        t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\n\s*\n+','\n',t).strip()
        yield f,t
def pg(t):
    m=re.search(r'الجزء:\s*(\d+)\s*-\s*الصفحة:\s*(\d+)',t) or re.search(r'الصفحة:\s*(\d+)',t)
    return m.groups() if m else None
def entries(k,pat=r'^[٠-٩0-9]+\s*-\s*$'):
    """split an epub into entries by lines matching pat (number line); returns [(name,label,text)]"""
    out=[];cur=None
    for f,t in pages(k):
        p=pg(t);lines=t.split('\n')
        i=0
        while i<len(lines):
            l=lines[i]
            if re.match(pat,l) and i+1<len(lines):
                cur=[lines[i+1].strip(),p,[]];out.append(cur);i+=2;continue
            if cur is not None and not l.startswith(('الصفحة:','الجزء:')): cur[2].append(l)
            i+=1
    return [(a,b,'\n'.join(c)) for a,b,c in out]
