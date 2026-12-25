import json,re,sys,glob,collections
s=open('coll/index.js',encoding='utf8').read();A=json.loads(s[s.index('(')+1:s.rindex(')')])
def rows(b,L):
    out=[]
    for f in b.get('files',{}).get(L,[]):
        t=open('coll/'+f[2],encoding='utf8').read();m=re.search(r'COLLDATA\("[^"]+","[^"]+",(.*)\)\s*;?\s*$',t,re.S);out+=json.loads(m.group(1))
    return out
LAT=re.compile('[A-Za-z]');DEV=re.compile('[\u0900-\u097f]');GUJ=re.compile('[\u0a80-\u0aff]');ARB=re.compile('[\u0600-\u06ff]')
res=[]
for b in A:
    if b.get('prose') or 'ar' not in b.get('langs',[]):continue
    try:ar={r[0]:r for r in rows(b,'ar')}
    except Exception as e:continue
    for L in ('ur','hi','en','fr'):
        if L not in b.get('langs',[]):continue
        try:rs={r[0]:r for r in rows(b,L)}
        except Exception:continue
        c=collections.Counter();c['ar']=len(ar)
        for i,a in ar.items():
            if not (a[1] or '').strip():continue
            r=rs.get(i);t=(r[1] if r else '') or ''
            if not t.strip():c['missing']+=1;continue
            c['have']+=1
            if re.match(r'^\s*§?\s*[\(\[]?\d+\s*[-–:\]\)/]|^\s*§?\d+\.\s',t):c['leadnum']+=1
            if t.count('(')!=t.count(')'):c['paren']+=1
            if t.count('﴿')!=t.count('﴾'):c['verse']+=1
            if L in('ur','hi') and re.search(r'[^\x00-\x7f]',t)==None:c['nonlocal']+=1
            if L=='ur' and LAT.search(re.sub(r'\([^)]*\)|\[[^\]]*\]','',t)) and len(re.findall('[A-Za-z]+',t))>3:c['latin']+=1
            if L=='hi' and ARB.search(re.sub('[﴿﴾«»]','',re.sub(r'[\u0600-\u06ff\s]+(?=[\u0600-\u06ff])','',t)))and len(ARB.findall(t))>40:c['arabic_in_hi']+=1
            if L in('en','fr') and DEV.search(t) :c['deva']+=1
            if L in('en','fr') and len(ARB.findall(t))>len(t)*0.5:c['mostly_arabic']+=1
            if re.search(r'ﷺ|ؓ|ؒ',t) and L=='ur':c['symbols']+=1
            if len(t)<6:c['tiny']+=1
        res.append((b['key'],L,dict(c)))
json.dump(res,open('/tmp/audit.json','w'))
tot=collections.Counter()
for k,L,c in res:
    for x,v in c.items():tot[(L,x)]+=v
for kk in sorted(tot):print(kk,tot[kk])
