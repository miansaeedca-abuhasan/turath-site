#!/usr/bin/env python3
"""grade/kind/field/tjNames for the 30 interface languages of 28-12-2026. Marker /*NEWGK*/."""
import json,re
s=open('index.html',encoding='utf-8').read()
assert '/*NEWGK*/' not in s
G="agreed s h d".split()
KD="translation intro_kitab intro_majmu intro sharh alfaz buhuth duroos extra".split()
FD="matn sanad chapter takhrij translation sharh alfaz buhuth duroos extra number semantic ref intro intro_kitab intro_majmu".split()
SIL={'it':'Lettera muta','nl':'Stille letter','vi':'Chữ không đọc','az':'Oxunmayan hərf','sq':'Shkronjë e pashqiptuar','fil':'Titik na hindi binibigkas','so':'Xaraf aan la akhrin','jv':'Aksara sing ora diwaca','ha':'Harafin da ba a karantawa','tk':'Okalmaýan harp','kmr':'Tîpa nexwendî','wo':'Araf bu ñu jàngul'}
def tjlat(sil,mad='Madd'):
    return ["Hamzat al-wasl","Lam shamsiyya",sil,mad+" tabii (2)",mad+" arid / lin (2, 4, 6)",mad+" muttasil (4, 5)",mad+" munfasil (4, 5)",mad+" lazim (6)","Ghunna","Ikhfa","Ikhfa shafawi","Idgham bi-ghunna","Idgham bila ghunna","Idgham shafawi","Idgham mutajanisayn","Idgham mutaqaribayn","Iqlab","Qalqala"]
D={}
for l in open('tools/ui_new/gk1.txt',encoding='utf8'):
    p=l.rstrip('\n').split('|');c=p[0];v=p[1:]
    D[c]={'grade':dict(zip(G,v[:4])),'kind':dict(zip(KD,v[4:13])),'field':dict(zip(FD,v[13:29])),'tjNames':None}
for l in open('tools/ui_new/tj1.txt',encoding='utf8'):
    p=l.rstrip('\n').split('|');D[p[0]]['tjNames']=p[1:]
for c,sil in SIL.items(): D[c]['tjNames']=tjlat(sil)
assert all(len(d['tjNames'])==18 for d in D.values()) and len(D)==30
k='\nI.ce=I.ce||{};'
i=s.index(k)
j=s.index('\n',i+1)
add=''.join("\nObject.assign(I.%s,%s);"%(c,json.dumps(d,ensure_ascii=False,separators=(',',':'))) for c,d in D.items())
s=s[:j]+add+"/*NEWGK*/"+s[j:]
open('index.html','w',encoding='utf-8').write(s);print('ok',len(D))
