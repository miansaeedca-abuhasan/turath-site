# Talkhis takhrij (field tks): colour red the number of the reference whose wording is the hadith's wording (TURATH_REFS ... lafz:true),
# only where tks has no red number yet AND that number stands exactly once in tks AND the book of the reference is named just before it.
# Nothing else is touched (no guess): the rest is written to <report.json>.   usage: tks_red_lafz.py [--write] <report.json>
import re,json,sys,glob
write='--write' in sys.argv;rep=[a for a in sys.argv[1:] if a!='--write'][0]
s=open('data/meta.js',encoding='utf8').read();i=s.index('window.TURATH_REFS=')+19;d=0;k=i
while True:
    c=s[k]
    if c=='{':d+=1
    elif c=='}':
        d-=1
        if d==0:break
    k+=1
R=json.loads(s[i:k+1])
MK='[-]'
STOP={'مسند','الإمام','في','صحيح','سنن','المعجم','الكبير','الأوسط','تفسيره','كتاب','بن','أبي','ابن','أبو'}
def words(l):return [w for w in re.split(r'\s+',re.sub(r'[()،]',' ',l)) if len(w)>2 and w not in STOP]
files=sorted(glob.glob('data/d[0-9]*.js'),key=lambda x:int(re.findall(r'\d+',x)[0]))
done=[];skip=[];cnt=0
for f in files:
    t=open(f,encoding='utf8').read();out=[];pos=0;ch=False
    for m in re.finditer(r'\{"num":(\d+),',t):
        n=int(m.group(1));st=m.start();e=t.find('{"num":',m.end());e=len(t) if e<0 else e
        seg=t[st:e];tm=re.search(r'"tks":"((?:[^"\\]|\\.)*)"',seg)
        if not tm:continue
        tks=json.loads('"'+tm.group(1)+'"')
        if any(re.search(r'\d',x) for x in re.findall('([^]*)?',tks)):continue
        lz=[x for x in R.get(str(n),[]) if x.get('lafz')]
        if not lz:continue
        if len(lz)!=1:skip.append((n,'several lafz refs'));continue
        num=str(lz[0]['number']);plain=re.sub(MK,'',tks)
        hits=list(re.finditer(r'(?<![\d/])'+num+r'(?![\d/])',plain))
        if len(hits)!=1:skip.append((n,'number %s found %d times in tks'%(num,len(hits))));continue
        h=hits[0];before=plain[max(0,h.start()-90):h.start()]
        if not any(w in before for w in words(lz[0]['label'])):skip.append((n,'book not named before the number (%s)'%lz[0]['label']));continue
        # position of that number in the marked string: walk both strings
        a=h.start();j=0;pi=0
        while pi<a:
            if re.match(MK,tks[j]):j+=1;continue
            j+=1;pi+=1
        while re.match(MK,tks[j]):j+=1
        L=len(num);pre=tks[:j];post=tks[j+L:]
        if pre.endswith('(') and post.startswith(')'):new=pre[:-1]+'('+num+')'+post[1:]
        else:new=pre+''+num+''+post
        assert re.sub(MK,'',new)==plain
        newlit=json.dumps(new,ensure_ascii=False)
        seg2=seg.replace(tm.group(0),'"tks":'+newlit,1)
        out.append((st,e,seg2));done.append((n,tks,new));ch=True
    if ch and write:
        res=[];p=0
        for st,e,s2 in out:res.append(t[p:st]);res.append(s2);p=e
        res.append(t[p:]);open(f,'w',encoding='utf8').write(''.join(res))
json.dump({'done':[d[0] for d in done],'skipped':skip},open(rep,'w'),ensure_ascii=False)
print('marked',len(done),'left',len(skip),'write' if write else 'dry run')
import collections;print(collections.Counter(x[1].split(' found')[0] if 'found' in x[1] else x[1][:30] for x in skip).most_common(6))
for d in done[:3]:print(d[0],d[2].replace('','<').replace('','>'))
