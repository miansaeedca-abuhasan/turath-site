#!/usr/bin/env python3
"""owner 15-12-2026: the honorific SYMBOLS ؑ ؒ ؓ never stay in Urdu book text (they sit glued to names: «ابو مالکؒأَسْوَدُ»); they become the written words.
Not touched: anything inside ﴿ … ﴾ (Quran marks), the Quranic pause mark ؐ, English/Arabic/Bangla books. Use: symbols_fix.py [--dry] [keys…]"""
import json,re,glob,os,sys,hashlib,datetime,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
F=re.compile(r'(?:ام|أم|بنت|عائشہ|عایشہ|فاطمہ|خدیجہ|حفصہ|زینب|سودہ|میمونہ|صفیہ|جویریہ|اسماء|رملہ|مریم|ہند|حلیمہ|آمنہ|امنہ|سمیہ|رقیہ|اروی|حواء|ہاجرہ|سارہ|صحابیہ|خاتون|والدہ|بیوی|زوجہ|ام المؤمنین|بہن|بیٹی)')
W={'ؑ':('علیہ السلام','علیہا السلام','علیہما السلام'),'ؒ':('رحمہ اللہ','رحمہا اللہ','رحمہما اللہ'),'ؓ':('رضی اللہ عنہ','رضی اللہ عنہا','رضی اللہ عنہما')}
def words(sym,ctx):
    t=ctx[-45:];toks=t.split()[-4:]
    dual=bool(re.search(r'\S+\s+(?:و|اور)\s+\S+\s*$',t.strip()))
    fem=bool(F.search(' '.join(toks[-3:])))
    return W[sym][2 if dual and not fem else (1 if fem else 0)]
def fixpiece(p,st):
    out=[];i=0
    for m in re.finditer(r'\s*([ؑ-ؓ])',p):
        ctx=p[:m.start()];sym=m.group(1);w=words(sym,ctx)
        out.append(p[i:m.start()])
        if ctx.rstrip().endswith(W[sym][0]) or ctx.rstrip().endswith(W[sym][1]) or ctx.rstrip().endswith(W[sym][2]):st['dup']+=1;i=m.end();continue
        nxt=p[m.end():m.end()+1]
        out.append(' '+w+(' ' if nxt and re.match(r'[ء-ۿ0-9]',nxt) else ''));i=m.end();st[sym]+=1
    out.append(p[i:]);return ''.join(out)
def fix(t,st):
    if not re.search(r'[ؑ-ؓ]',t):return t
    parts=re.split(r'(﴿[^﴾]*﴾)',t)
    return ''.join(x if x.startswith('﴿') else fixpiece(x,st) for x in parts)
if __name__=='__main__':
    dry='--dry' in sys.argv;keys=[a for a in sys.argv[1:] if not a.startswith('--')]
    idx=open('coll/index.js',encoding='utf8').read();off=json.load(open('offline.json',encoding='utf8'));st=collections.Counter();per={}
    live=set(re.findall(r'"([a-z0-9_]+_ur_\d+_[0-9a-f]{6}\.js)"',idx))
    for fn in sorted(live):
        key=fn.rsplit('_',3)[0]
        if keys and key not in keys:continue
        t=open('coll/'+fn,encoding='utf8').read();s0=sum(st.values());t2=fix(t,st)
        if t2==t:continue
        per[key]=per.get(key,0)+sum(st.values())-s0
        if dry:continue
        h=hashlib.md5(t2.encode()).hexdigest();nf=re.sub(r'_[0-9a-f]{6}\.js$','_'+h[:6]+'.js',fn)
        open('coll/'+nf,'w',encoding='utf8').write(t2)
        if nf!=fn:os.remove('coll/'+fn)
        idx=idx.replace(fn,nf)
        for g in off['groups']:
            for x in g['f']:
                if x[0]=='coll/'+fn:g['b']+=len(t2.encode())-x[3];x[0]=x[2]='coll/'+nf;x[1]=h[:10];x[3]=len(t2.encode())
    if not dry:
        open('coll/index.js','w',encoding='utf8').write(idx);off['v']=datetime.datetime.now(datetime.UTC).strftime('%Y%m%d%H%M')
        open('offline.json','w',encoding='utf8').write(json.dumps(off,ensure_ascii=False,separators=(',',':')))
    print(dict(st));print(per)
