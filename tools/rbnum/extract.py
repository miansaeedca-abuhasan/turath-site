"""EPUB -> entries [(printed number, text)] ; caches /tmp/rbn/<name>.json"""
import zipfile,re,json,os,sys,glob
AD=str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹','01234567890123456789')
def pages(path):
    z=zipfile.ZipFile(path)
    names=[n for n in z.namelist() if n.endswith(('.xhtml','.html'))]
    def key(n):
        return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)',n)]
    names.sort(key=key)
    out=[]
    for n in names:
        t=z.read(n).decode('utf8','ignore')
        t=re.sub(r'<(br|/p|/div|/h\d)[^>]*>','\n',t);t=re.sub(r'<[^>]+>','',t)
        import html;t=html.unescape(t);out.append(t)
    return out
NUM=re.compile(r'^[ \t]*([٠-٩0-9]+)[ \t]*[-–—][ \t]+(.*?)(?=^[ \t]*[٠-٩0-9]+[ \t]*[-–—][ \t]+|\Z)',re.S|re.M)
def entries(path):
    ents=[];npg=0;hit=0
    for t in pages(path):
        npg+=1;f=False
        for m in NUM.finditer(t):
            ents.append((int(m.group(1).translate(AD)),m.group(2)));f=True
        hit+=f
    return ents,npg,hit
if __name__=='__main__':
    D='/mnt/user-data/attachments/c78c1915-dfa8-5395-875d-805b90bb4e15/'
    res={}
    for p in sorted(glob.glob(D+'*.epub')):
        nm=os.path.basename(p)
        try:e,npg,hit=entries(p)
        except Exception as x:res[nm]=('ERR',str(x)[:50]);continue
        res[nm]=(len(e),npg,hit)
        json.dump(e,open('/tmp/rbn/'+nm+'.json','w'),ensure_ascii=False)
    json.dump(res,open('/tmp/rbn/survey.json','w'))
    ok=[k for k,v in res.items() if v[0]!='ERR' and v[0]>=20 and v[2]>=0.3*v[1]]
    print(len(res),'epubs; with numbered entries:',len(ok))
