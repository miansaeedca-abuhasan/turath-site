import json,re,glob,os
def addfz(sid,fname,rows,h='احادیث میں فضائل (صحیح فضائل صحابہ سے)'):
    R={}
    for f in glob.glob('coll/fazail_ur_1_0f0c3a.js'):
        s=open(f,encoding='utf8').read();m=re.search(r'COLLDATA\("[^"]+","[^"]+",(.*)\);\s*$',s,re.S)
        for r in json.loads(m.group(1)): R[r[0]]=r[1]
    p='tools/salaf/bio/%d_%s.json'%(sid,fname)
    d=json.load(open(p,encoding='utf8'))
    d[0]['parts']=[x for x in d[0]['parts'] if x['h']!=h]
    d[0]['parts'].insert(1,{'h':h,'p':[R[n].strip()+'{{صحیح فضائل صحابہ (الجامع الکامل کی ذیلی کتاب)، ترتیب نمبر %d}}'%n for n in rows]})
    json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
