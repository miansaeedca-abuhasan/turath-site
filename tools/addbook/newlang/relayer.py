"""Apply a text fix to translation layers and write them back (registry + offline updated). usage: relayer.py <fix name>"""
import sys,json,re
sys.path.insert(0,'tools/addbook/newlang');sys.path.insert(0,'tools/verse_fix')
import lib
from balance import fix as balance
def load(f):
    t=open('coll/'+f,encoding='utf8').read();return json.loads(re.search(r'COLLDATA\("[^"]+","[^"]+",(.*)\)\s*;?\s*$',t,re.S).group(1))
DEV=str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹','०१२३४५६७८९०१२३४५६७८९')
def hidig(t):
    return t if not re.search('[\u0900-\u097f]',t) else re.sub('[٠-٩۰-۹]',lambda m:m.group().translate(DEV),t) if len(re.findall('[\u0900-\u097f]',t))>len(re.findall('[\u0600-\u06ff]',t)) else t
def lead3(t):
    # 25-12-2026: Roman-Urdu / Tamil / Indonesian sources keep the printed number in front («777: …», «[2 - Musnad …] …», «[2 -] Wuzu … hai. 6 - …»): number out, kitab/bab title becomes a § heading
    u=re.sub(r'^\s*\d{1,6}:\s+','',t,count=1)
    k0=re.match(r'^([^\[\]]{1,160}?)\.\s*\[\s*\d{1,4}\s*-\s*\]\s*[^.]{1,200}\.\s+\d{1,6}\s*-\s+(.+)$',u,re.S)
    if k0: return '§'+k0.group(1).strip()+'\n'+k0.group(2)
    m=re.match(r'^\[\s*\d{1,4}\s*-\s*([^\]]*)\]\s*(.*)$',u,re.S)
    if not m: return u
    ti,rest=m.group(1).strip(),m.group(2)
    if ti: return '§['+ti+']\n'+rest if rest.strip() else u
    k=re.match(r'^(.{1,200}?)\.\s+\d{1,6}\s*-\s+(.+)$',rest,re.S)
    if k: return '§'+k.group(1).strip()+'\n'+k.group(2)
    return rest
def lead6(t):
    # 25-12-2026 (second batch tr/de/bs): «[Title]. 170 - text» -> § heading + text; then the «[N -]» forms of lead3
    m=re.match(r'^\[([^\]\[]{3,250})\][.\s]*\d{1,6}\s*-\s+(.+)$',t,re.S)
    if m and not re.match(r'^\d',m.group(1)): return '§['+m.group(1).strip()+']\n'+m.group(2)
    return lead3(t)
import honor
FIX={'honor':(tuple(sorted(set(honor.RULES)|set(honor.LAT)|{'bn','ckb','fa','ps','so','ta','ru','nl','zh'})),None),'lead6':(('tr','de','bs'),lead6),'verse':(('ur',),balance),'hidig':(('hi',),hidig),'lead3':(('rur','ta','id'),lead3)}
def main(name):
    Ls,f=FIX[name];s=open('coll/index.js',encoding='utf8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
    o=json.load(open('offline.json',encoding='utf8'));ch=0
    for B in A:
      for L in Ls:
        if L not in B.get('files',{}):continue
        rows=[];n=0
        for x in B['files'][L]:
            for r in load(x[2]):
                if name=='honor':
                    def rec(o):
                        return honor.fix(L,o) if isinstance(o,str) else [rec(x) for x in o] if isinstance(o,list) else {k:rec(v) for k,v in o.items()} if isinstance(o,dict) else o
                    u=rec(r)
                    if u!=r:n+=1
                    rows.append(u);continue
                t=r[1]
                if isinstance(t,str) and t:
                    u=honor.fix(L,t) if name=='honor' else f(t)
                    if u!=t:r=[r[0],u]+list(r[2:]);n+=1
                rows.append(r)
        if not n:continue
        fl=lib.write_files(B['key'],L,rows);B['files'][L]=[[a,b,nm] for a,b,nm,_,_ in fl]
        g=[x for x in o['groups'] if x['id']=='c_'+B['key']]
        if g:
            g=g[0];g['f']=[x for x in g['f'] if not re.search(r'coll/%s_%s_'%(B['key'],L),x[0])]+[['coll/'+nm,h,'coll/'+nm,sz] for a,b,nm,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
        print(B['key'],L,n,flush=True);ch+=n
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o));print('total',ch)
main(sys.argv[1])
