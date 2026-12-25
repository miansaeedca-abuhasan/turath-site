#!/usr/bin/env python3
"""Sahih Ibn Hibban (Urdu): the site's Arabic rows end with the Ihsan number «[157]»; the owner's Urdu JSON is numbered the same way.
Rows are joined by that number (no guessing); rows without a number are matched by Arabic similarity to the still unused entries.
Writes /tmp/res3_ibnhibban.json and /tmp/ihb_an.json (new registry `an`)."""
import json,re,subprocess
T=str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹','01234567890123456789')
rows=json.load(open('/tmp/ihb_ar.json'))
d=json.load(open('/mnt/user-data/uploads/c77ee65a-Sahih_Ibn_Hibban_Urdu.json'))['entries']
E=re.compile(r'\[\s*([0-9٠-٩]+)\s*\]\s*\.?\s*$')
byn={};
for e in d:byn.setdefault(str(e['number']),e)
HH=re.compile('[\u064b-\u0652\u0670\u0640]')
def tk(t):return HH.sub('',re.sub(r'[^\u0600-\u06ff ]',' ',t)).split()
def bag(t):
    w=tk(t)[:50];return set(zip(w,w[1:]))
rownum={};used=set()
for i,t in rows:
    ms=re.findall(r'\[\s*([0-9٠-٩]+)\s*\]',t.strip()[-160:])
    if ms:
        n=ms[-1].translate(T)
        if n in byn and n not in used:rownum[i]=n;used.add(n)
rest=[i for i,_ in rows if i not in rownum];R=dict(rows)
cand={n:bag(e['arabic']) for n,e in byn.items() if n not in used}
nfound=0
for i in rest:
    b=bag(R[i])
    if len(b)<6:continue
    sc=sorted(((len(b&cb)/max(1,len(b|cb)),n) for n,cb in cand.items() if n not in used),reverse=True)[:2]
    if sc and sc[0][0]>=0.35 and (len(sc)<2 or sc[0][0]-sc[1][0]>=0.1):
        rownum[i]=sc[0][1];used.add(sc[0][1]);nfound+=1
print('numbered by [N]',len(rownum)-nfound,'by similarity',nfound,'rows without',len(rows)-len(rownum),'entries unused',len(byn)-len(used))
def ur(n):
    u=byn[n]['urdu'].strip();u=re.sub(r'\s*\[[\d۰-۹٠-٩]+/[\d۰-۹٠-٩]+\]\s*',' ',u).strip();return u
res=[[i,ur(rownum[i])] for i,_ in rows if i in rownum]
json.dump({'ibnhibban':res},open('/tmp/res3_ibnhibban.json','w'),ensure_ascii=False)
# registry `an`: runs of consecutive printed numbers; rows without a number get '•'
an={'_r':[]};run=None
for i,_ in rows:
    if i in rownum:
        if not rownum[i].isdigit():an[str(i)]=rownum[i];continue
        n=int(rownum[i])
        if run and run[0]+run[2]==i and run[1]+run[2]==n:run[2]+=1
        else:
            run=[i,n,1];an['_r'].append(run)
    else:an[str(i)]='•'
json.dump(an,open('/tmp/ihb_an.json','w'),ensure_ascii=False)
print(len(an['_r']),'runs')
