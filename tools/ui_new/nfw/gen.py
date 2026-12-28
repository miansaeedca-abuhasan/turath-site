import json,sys,glob
K="h hno bk tot vs juz ruku sura taf more eve mor adv par pars prn sim cho rep rnd va vu ve nov first shown d ah ib ob wd ahd ab ub eb ch all nowh inb noay".split()
out={}
for f in sorted(glob.glob(__file__.rsplit('/',1)[0]+'/b*.txt')):
    for ln in open(f,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln: continue
        p=ln.split('|'); c=p[0]; v=p[1:]
        if len(v)!=40: print('BAD',c,len(v)); sys.exit(1)
        out[c]=dict(zip(K,v))
json.dump(out,open('/tmp/nfw_new.json','w'),ensure_ascii=False)
print(len(out),list(out))
