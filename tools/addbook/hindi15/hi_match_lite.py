import json,re
HAR=re.compile('[ً-ٰٟۖ-ۭـ]')
def norm(t):
    t=HAR.sub('',t);t=re.sub('[أإآٱ]','ا',t);t=t.replace('ى','ي').replace('ة','ه').replace('ی','ي').replace('ک','ك').replace('ہ','ه')
    return re.sub('[^ء-ي]','',t)
def load(reg,key,lang):
    R={x['key']:x for x in reg};rows={}
    for x,y,fn in R[key]['files'].get(lang,[]):
        t=open('coll/'+fn,encoding='utf8').read()
        for r in json.loads(t[t.index('[',t.index(',',t.index(',')+1)):t.rindex(')')]):rows[r[0]]=r[1]
    return rows
