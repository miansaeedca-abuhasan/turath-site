"""Build a bio from a Tarikh al-Islam (sh12397) entry. build_ti(sid,fname,start_row,number,ur,ar,spec)
spec = [(heading,[(urdu_para,[seg idx])])]; Arabic text = used segments verbatim (marks [١] removed)."""
import sys,os,re,json
sys.path.insert(0,'tools/salaf')
import tient,xadd
def build_ti(sid,fname,R,num,ur,ar,spec):
    t=tient.get(R,num);S=tient.segs(t[3] if isinstance(t,tuple) else t)
    ent=[e for e in tient.entries() if e[0]==R and e[2]==num][0]
    pgs=xadd.pg('sh12397',list(range(ent[0],ent[1]+1)))
    assert pgs,'no pages'
    f='{{تاریخ الاسلام، امام ذہبی، %s}}'%pgs
    used=sorted({i for _,ps in spec for _,sg in ps for i in sg})
    cl=lambda s:re.sub(r'\s*\[[٠-٩]+\]\s*',' ',s).strip()
    txt='\n'.join(cl(S[i]) for i in used if i<len(S))
    parts=[{'h':h,'p':[u.rstrip()+f for u,sg in ps]} for h,ps in spec]
    lab='مصدر: تاریخ الاسلام (%s)'%pgs
    out=[{'replace':sid,'ur':ur,'ar':ar,'arabic':{'book':'sh12397','row':R,'label':lab,'text':txt},'parts':parts}]
    json.dump(out,open('tools/salaf/bio/%d_%s.json'%(sid,fname),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(sid,'ok',len(parts),sum(len(p['p']) for p in parts),pgs,len(S))

def build_bg(sid,fname,R,ur,ar,spec,key='sh23764',book='تاریخ بغداد، خطیب بغدادی'):
    """Same as build_ti for an entry of Tarikh Baghdad (one row = one entry)."""
    from src import rows
    t=[r for r in rows(key) if r[0]==R][0][1];S=tient.segs(t)
    pgs=xadd.pg(key,[R]);assert pgs,'no pages'
    f='{{%s، %s}}'%(book,pgs)
    used=sorted({i for _,ps in spec for _,sg in ps for i in sg})
    cl=lambda s:re.sub(r'\s*\[[٠-٩]+\]\s*',' ',re.sub(r'\(\d+\)','',s)).strip()
    txt='\n'.join(cl(S[i]) for i in used if i<len(S))
    parts=[{'h':h,'p':[u.rstrip()+f for u,sg in ps]} for h,ps in spec]
    out=[{'replace':sid,'ur':ur,'ar':ar,'arabic':{'book':key,'row':R,'label':'مصدر: %s (%s)'%(book,pgs),'text':txt},'parts':parts}]
    json.dump(out,open('tools/salaf/bio/%d_%s.json'%(sid,fname),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(sid,'ok',len(parts),sum(len(p['p']) for p in parts),pgs,len(S))
