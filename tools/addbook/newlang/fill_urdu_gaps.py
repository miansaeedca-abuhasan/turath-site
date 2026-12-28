#!/usr/bin/env python3
"""Owner 27-12-2026: Urdu translation was missing on some rows of Bukhari, Muslim, Nasai, Ibn Majah although the owner's DB files hold it.
Rows are found by Arabic 3-word shingles (Jaccard >= 0.8; >= 0.95 when that translation already stands on another row),
glyphs of the DB (FDFA, FDDC, FDE4 ...) written out, حضرت before a Companion -> سیدنا/سیدہ. Needs /tmp/out/*.json (export of the current layer) and the owner's DB files."""
import sqlite3,json,re,sys,glob
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
U='/var/lib/claude-uploads/'
SRC={'bukhari':U+'1581a994bd15607e.disk/bukhari.db','muslim':U+'61bd0dcfba1234a2.disk/61d7c036-muslim.db','nasai':U+'61bd0dcfba1234a2.disk/75f4cc13-nisai.db','ibnmajah':U+'61bd0dcfba1234a2.disk/d964c90a-ibn-e-maja.db'}
G={'\ufdfa':'صلی اللہ علیہ وسلم','\ufddc':'رضی اللہ عنہ','\ufde4':'علیہ السلام','\ufde2':'رضی اللہ عنہم','\ufdeb':'رحمہ اللہ','\ufde9':'علیہما السلام','\ufded':'رحمہم اللہ'}
FEM={'عائشہ','حفصہ','زینب','فاطمہ','میمونہ','صفیہ','جویریہ','خدیجہ','اسماء','سودہ','رملہ','ام','امہ','ربیع','ربیعہ','اروی','فاختہ','سلمی','لیلی','حمنہ','برہ','بریرہ','سمرہ','ہند','اسماءبنت','رمیصاء','حبیبہ','کبشہ','سہلہ','فاطمۃ','عفراء','نسیبہ','خولہ','ملیکہ'}
def N(t):
    t=re.sub(r'[\u064b-\u065f\u0670\u0640]','',t or '');t=re.sub(r'[أإآٱ]','ا',t);t=t.replace('ى','ي').replace('ة','ه')
    return re.sub(r'[^\u0621-\u064a ]',' ',t).split()
sh=lambda w:set(tuple(w[i:i+3]) for i in range(max(0,len(w)-2)))
def clean(u):
    u=u.replace('\u200f','').replace('\u200e','')
    toks=re.split(r'(\s+|\ufddc|\ufdfa|\ufde4|\ufde2|\ufdeb|\ufde9|\ufded)',u);toks=[t for t in toks if t!='']
    out=[];last_name=[]
    for i,t in enumerate(toks):
        if t=='\ufddc':
            w=[x for x in last_name[-4:]]
            fem=any(x in FEM or x.startswith('ام') for x in w)
            out.append(' رضی اللہ عنہا ' if fem else ' رضی اللہ عنہ ')
            last_name=[]
        elif t in G: out.append(' '+G[t]+' ');last_name=[]
        else:
            out.append(t)
            if t.strip(): last_name.append(t)
            if t.strip() in ('سے','نے','کو','کا','کی','کے'): last_name=[]
    u=''.join(out)
    toks=re.split(r'(\s+)',u);ws=[i for i,t in enumerate(toks) if t.strip()]
    for a,i in enumerate(ws):
        if toks[i]=='حضرت':
            nxt=toks[i:ws[min(a+10,len(ws)-1)]+1];s=''.join(nxt)
            if 'رضی اللہ عنہا' in s.split('رضی اللہ عنہ ')[0] or re.search(r'رضی اللہ عنہا',s) and not re.search(r'رضی اللہ عنہ(?!ا)',s): toks[i]='سیدہ'
            elif 'رضی اللہ عنہ' in s: toks[i]='سیدنا'
    u=''.join(toks);u=re.sub(r'[ \t]+',' ',u).strip()
    return u
def tidy(u): return re.sub(r'\s+([،؛:۔؟!])',r'\1',u)
def spaced(u):
    u=tidy(u);u=re.sub(r'\s*([،؛:۔؟])\s*',r' \1 ',u);u=re.sub(r'\(\s*',r'( ',u);u=re.sub(r'\s*\)',r' )',u);return re.sub(r'\s+',' ',u).strip()
if __name__=='__main__':
    write='--write' in sys.argv
    s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A}
    NAMES={'bukhari':'Sahih_Bukhari','muslim':'Sahih_Muslim','nasai':'Sunan_Nasai','ibnmajah':'Sunan_Ibn_Majah'}
    report={}
    for key,fn in NAMES.items():
        d=json.load(open(f'/tmp/out/{fn}.json'));H=d['hadith']
        c=sqlite3.connect(SRC[key]);rows=c.execute('select HadeesNumber,HadithArabicText,HadithUrduText from hadith').fetchall()
        db=[(n,sh(N(a)),u) for n,a,u in rows if u and u.strip()]
        used=set(re.sub(r'\s+','',h['urdu'])[:60] for h in H if h['urdu'])
        add={};skip=[]
        for h in H:
            if h['urdu']: continue
            sa=sh(N(h['arabic']))
            if not sa: skip.append(h['id']);continue
            best=max(db,key=lambda r:len(sa&r[1])/max(1,len(sa|r[1])));j=len(sa&best[1])/len(sa|best[1])
            u2=re.sub(r'\s+','',best[2])[:60] in used
            if j>=(0.9 if u2 else 0.7): add[h['id']]=(clean(best[2]),round(j,2))
            else: skip.append(h['id'])
        report[key]=(len(add),skip)
        print(key,'fill',len(add),'left',len(skip),skip[:30])
        if write and add:
            rows_=[]
            for x in K[key]['files']['ur']: rows_.extend(m.load('coll/'+x[2]))
            have={r[0] for r in rows_}
            style=(sum(1 for r in rows_ if ' ،' in r[1])>len(rows_)/2)
            sample=next((r for r in rows_ if len(r)==4),None)
            for i,(t,j) in list(add.items()):
                if i in have: del add[i];continue
                if sample is None: rows_.append([i,tidy(t)])
                else: rows_.append([i,spaced(t) if style else tidy(t),'',{'u2':tidy(t)}])
            rows_.sort(key=lambda r:r[0])
            fl=lib.write_files(key,'ur',rows_);K[key]['files']['ur']=[[a,b,n] for a,b,n,_,_ in fl]
            o=json.load(open('offline.json',encoding='utf-8'))
            for g in o['groups']:
                if g['id']=='c_'+key:
                    g['f']=[x for x in g['f'] if not re.search(r'coll/%s_ur_'%key,x[0])]+[['coll/'+n,h,'coll/'+n,sz] for x,y,n,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
            open('offline.json','w',encoding='utf-8').write(lib.jd(o))
            open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')')
    json.dump({k:{'filled':v[0],'left':v[1]} for k,v in report.items()},open('/tmp/fill_report.json','w'))
