# Arabic tafsir books (sh43 Tabari, sh8658 Ibn Abi Hatim, sh12217 Baghawi, sh1503 Ibn Kathir): index of the rows that explain an ayah
# -> coll/ny/<key>_ay_<md5>.js = ARAY("key",[[globalAyahIdx0, rowId],...]) sorted by row; used by the surah/ayah jump box (owner 23-12-2026).
# A row counts when a «﴿…﴾» verse stands in its first 150 letters and the verse is found (3-gram containment >=0.8) inside a window of the Quran that moves forward only.
import re,json,sys,hashlib,os
HAR=re.compile('[ً-ٰٟۖ-ۭـ࣓-ࣿ]')
def norm(s):
    s=HAR.sub('',s)
    for a,b in (('ٱ','ا'),('ى','ي'),('ی','ي'),('ک','ك'),('ہ','ه'),('ۃ','ة'),('أ','ا'),('إ','ا'),('آ','ا'),('ؤ','و'),('ئ','ي'),('ء',''),('ٰ','')):s=s.replace(a,b)
    return re.sub(r'[^ء-ي]','',s)
g3=lambda x:set(x[i:i+3] for i in range(len(x)-2))
q=open('quran/ar_uthmani.js',encoding='utf8').read();Q=json.loads(q[q.index('["ar_uthmani",')+14:q.rindex(']')])
G=[g3(norm(v)) for v in Q]
s=open('coll/index.js',encoding='utf8').read();reg=json.loads(s[s.index('(')+1:s.rindex(')')])
def rows(b):
    out=[]
    for a,e,f in b['files']['ar']:
        t=open('coll/'+f,encoding='utf8').read();out+=json.loads(t[t.index(',[[')+1:t.rindex(')')])
    return out
VR=re.compile(r'﴿([^﴾]{6,}?)﴾')
def build(key):
    b=[x for x in reg if x['key']==key][0];cur=0;res=[];miss=0
    for r in rows(b):
        tx=r[1];m=VR.search(tx[:220])
        if not m: continue
        x=g3(norm(m.group(1)))
        if len(x)<6: continue
        best=None
        for k in range(max(0,cur-3),min(len(G),cur+500)):
            if not G[k]: continue
            sc=len(x&G[k])/len(x)
            if sc>=0.8 and (best is None or sc>best[0]+1e-9): best=(sc,k)
        if best:
            cur=best[1];res.append([best[1],r[0]])
    return res
if __name__=='__main__':
    for key in sys.argv[1:]:
        res=build(key);print(key,len(res),res[:5],res[-3:])
        body='ARAY(%s,%s);'%(json.dumps(key),json.dumps(res,separators=(',',':')))
        os.makedirs('coll/ny',exist_ok=True);h=hashlib.md5(body.encode()).hexdigest()[:6]
        for f in os.listdir('coll/ny'):
            if f.startswith(key+'_ay_'): os.remove('coll/ny/'+f)
        open('coll/ny/%s_ay_%s.js'%(key,h),'w').write(body);print('coll/ny/%s_ay_%s.js'%(key,h))
