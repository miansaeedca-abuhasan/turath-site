import json,re,sys
src=sys.argv[1]
d=json.load(open(src,encoding='utf8'))
dv=str.maketrans('0123456789','०१२३४५६७८९')
dev=lambda n:str(n).translate(dv)
MK=re.compile(r'(?<=[^\s\d(.]),?(\d{1,2})(?=[\s।,;:)]|$)')
bys={}
for e in d: bys.setdefault(int(e['surah']),[]).append(e)
stat=[0,0]
def conv(e):
    t=(e.get('translation') or '').strip()
    fns=[f.strip() for f in (e.get('footnotes') or []) if f and f.strip()]
    n=[0]
    def rp(m): n[0]+=1; return '['+dev(n[0])+']'
    t2=MK.sub(rp,t)
    out=t2
    if fns:
        if n[0] and n[0]==len(fns):
            out+='\n\n'+'\n'.join('['+dev(i+1)+'] '+g for i,g in enumerate(fns)); stat[0]+=1
        else:
            if n[0]: stat[1]+=1
            out=t+'\n\n'+'\n\n'.join(fns) if n[0] else out+'\n\n'+'\n\n'.join(fns)
    intro=e.get('surah_intro')
    if intro and int(e['ayah'])==1: out=intro.strip()+'\n\n'+out
    return out
sizes=[];data={}
for s in range(1,115):
    data[s]=[[int(e['ayah']),int(e['ayah']),conv(e)] for e in bys[s]]
    sizes.append(sum(len(json.dumps(x,ensure_ascii=False)) for x in data[s]))
tot=sum(sizes);part=1;acc=0;where={};parts={1:{},2:{},3:{}}
for s in range(1,115):
    if acc>tot*part/3 and part<3: part+=1
    acc+=sizes[s-1];where[str(s)]=part;parts[part][str(s)]=data[s]
for p in (1,2,3):
    open(f'quran/tafsir/ne_ahsanul_{p}.js','w',encoding='utf8').write('QTAFSIR("ne_ahsanul",'+json.dumps(parts[p],ensure_ascii=False,separators=(',',':'))+');')
idx=open('quran/tafsir/index.js',encoding='utf8').read()
m=re.search(r'\{"key": ?"ne_ahsanul".*?"where": ?\{[^}]*\}\}',idx)
ent=json.dumps({"key":"ne_ahsanul","lang":"ne","ur":"تفسیر احسن البیان - حافظ صلاح الدین یوسف (نیپالی)","en":"Tafsir Ahsanul Bayan - Hafiz Salahuddin Yusuf (Nepali)","parts":3,"where":where},ensure_ascii=False)
idx=idx[:m.start()]+ent+idx[m.end():]
open('quran/tafsir/index.js','w',encoding='utf8').write(idx)
print('numbered entries',stat[0],'marks!=notes (unnumbered)',stat[1])
