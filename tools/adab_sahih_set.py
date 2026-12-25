# Which rows of Al-Adab al-Mufrad (site rows 1..1322) are also in Sahih al-Adab al-Mufrad (Albani): read from the number «sahih/adab» that starts every row of the site book sahihadabmufrad; rows without a readable number are matched by their Arabic text. Writes tools/adab_sahih_set.json
import re,json
def load(f):
    t=open(f,encoding='utf8').read();return json.loads(t[t.index('[['):t.rindex(']]')+2])
def norm(s):
    s=re.sub('[\u064b-\u0652\u0640\u0670\u0651]','',s);s=re.sub('[إأآٱ]','ا',s);s=s.replace('ى','ي').replace('ة','ه')
    return re.sub('[^ء-ي ]',' ',s)
def sh(x,n=3):
    w=norm(x).split();return set(tuple(w[i:i+n]) for i in range(len(w)-n+1))
s=open('coll/index.js',encoding='utf8').read();i=s.index('"key":"sahihadabmufrad"');seg=s[i:i+4000]
sa=[]
for f in re.findall(r'"(sahihadabmufrad_ar_\d+_\w+\.js)"',seg): sa+=load('coll/'+f)
ar=load('coll/adab_ar_1_af0077.js')
P=[re.compile(r'^\s*\(\s*\d+\s*/\s*\d+\s*\)\s*/\s*(\d+)'),re.compile(r'^\s*\d+\s*/\s*\(\s*(\d+)\s*/\s*\d+'),re.compile(r'^\s*\d+\s*/\s*(\d+)')]
have=set();rest=[]
for r in sa:
    for p in P:
        m=p.match(r[1])
        if m: have.add(int(m.group(1)));break
    else: rest.append(r)
A={r[0]:sh(r[1]) for r in ar}
for r in rest:
    a=sh(r[1])
    if len(a)<3: continue
    best=max(A.items(),key=lambda z:len(a&z[1])/max(1,min(len(a),len(z[1]))))
    sc=len(a&best[1])/max(1,min(len(a),len(best[1])))
    print('text-match',r[0],best[0],round(sc,2))
    if sc>=.6: have.add(best[0])
have={h for h in have if 1<=h<=1322}
print(len(have))
json.dump(sorted(have),open('tools/adab_sahih_set.json','w'))
