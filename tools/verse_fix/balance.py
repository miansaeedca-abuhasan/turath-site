"""Balance lone ﴿ / ﴾ in Urdu rows: a verse whose opening or closing ornate bracket is missing gets it, found by the run of vocalised Arabic words next to the existing one (owner rule: ornate brackets only around real Arabic verses)."""
import re
HAR=re.compile('[\u064b-\u0652\u0670\u06d6-\u06ed]')
def voc(tok):return bool(HAR.search(tok)) or tok in('ۚ','ۖ','ۗ','ۘ','ۙ','ۛ','۞')
def fix(t):
    o,c=t.count('﴿'),t.count('﴾')
    if o==c:return t
    if o==0 and c==1 or (c-o==1 and o==t.count('﴿')):
        pass
    # closing without opening: scan each ﴾ that has no opener before it
    depth=0;out=t
    pos=[(m.start(),m.group()) for m in re.finditer('[﴿﴾]',t)]
    stack=[];bad=[]
    for p,ch in pos:
        if ch=='﴿':stack.append(p)
        elif stack:stack.pop()
        else:bad.append(('c',p))
    for p in stack:bad.append(('o',p))
    if len(bad)!=1 or abs(o-c)!=1:return t
    for kind,p in sorted(bad,key=lambda x:-x[1]):
        if kind=='c':
            head=out[:p];toks=head.split(' ');k=len(toks);n=0
            while k>0 and voc(toks[k-1].strip('()[]')) :k-=1;n+=1
            if n<2 or '\n' in ' '.join(toks[k:]) or '«' in ' '.join(toks[k:]):return t
            out=' '.join(toks[:k])+(' ' if k else '')+'﴿'+' '.join(toks[k:])+out[p:]
        else:
            tail=out[p+1:];toks=tail.lstrip().split(' ');n=0
            while n<len(toks) and voc(toks[n].strip('()[]')) :n+=1
            if n<2 or '\n' in ' '.join(toks[:n]) or '«' in ' '.join(toks[:n]):return t
            lead=len(tail)-len(tail.lstrip());rest=' '.join(toks[n:])
            out=out[:p+1]+tail[:lead]+' '.join(toks[:n])+'﴾'+(' ' if rest else '')+rest
    return out if out.count('﴿')==out.count('﴾') else t
