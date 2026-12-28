#!/usr/bin/env python3
"""Fifth batch (28-12-2026): more interface languages. usage: python3 tools/ui_new/wire5.py it nl ...
Texts: tools/ui_new/txt/<code>.txt (314 lines, order of tr.S). Idempotent per code. Words/install texts/audio fall back to English."""
import sys,json,re
sys.path.insert(0,'tools/ui_new')
import tr
KEYS=list(tr.S)
codes=sys.argv[1:]
js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
s=open('index.html',encoding='utf-8').read()
LEN=dict(re.findall(r"(\w+):'([^']*)'",re.search(r"const LEN=\{(.*?)\};",s,re.S).group(1)))
XL=dict(re.findall(r"(\w+):'([^']*)'",re.search(r"const XLN0=\{(.*?)\},XLN=",s,re.S).group(1)))
RTL={'ckb','ug','sd'}
def add_list(pat,code,fmt):
    global s
    m=re.search(pat,s,re.S);assert m,pat
    body=m.group(1)
    if ("'%s'"%code) in body: return
    s=s[:m.end(1)]+fmt+s[m.end(1):]
for c in codes:
    vals=open('tools/ui_new/txt/%s.txt'%c,encoding='utf-8').read().split('\n')
    if vals and vals[-1]=='':vals.pop()
    assert len(vals)==len(KEYS),(c,len(vals))
    assert c in XL and c in LEN,c
    if 'I.%s=I.%s||{}'%(c,c) not in s:
        i=s.index('\nI.pa=I.pa||{}');j=s.index('\n',i+1)
        s=s[:j+1]+"I.%s=I.%s||{};Object.assign(I.%s,%s);\n"%(c,c,c,js(dict(zip(KEYS,vals))))+s[j+1:]
    add_list(r"const NLC=\[([^\]]*)\]",c,",'%s'"%c)
    for pat in (r"const TLY=\[([^\]]*)\]",r"const UIS = \[([^\]]*)\]"):
        add_list(pat,c,",'%s'"%c if 'TLY' in pat else ", '%s'"%c)
    # code lists with ', ' spacing that end in 'pa']
    for m in list(re.finditer(r"\[('ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne', 'fa', 'tr', 'rur'[^\]]*)\]",s)):pass
    s=re.sub(r"(\['ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne', 'fa', 'tr', 'rur'[^\]]*?)(?<!'%s')\](\.sort|\.forEach)"%c if False else r"(\['ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne', 'fa', 'tr', 'rur'[^\]]*?)\](\.sort)",lambda m:m.group(0) if "'%s'"%c in m.group(1) else m.group(1)+", '%s']"%c+m.group(2),s)
    s=re.sub(r"(for \(const l of \['ar', 'ur', 'en'[^\]]*?)\]\)",lambda m:m.group(0) if "'%s'"%c in m.group(1) else m.group(1)+", '%s'])"%c,s,count=1)
    s=re.sub(r"(const tr = \{\}; \['ur', 'en', 'bn'[^\]]*?)\]\.forEach",lambda m:m.group(0) if "'%s'"%c in m.group(1) else m.group(1)+", '%s'].forEach"%c,s,count=1)
    if (",%s:'%s'}[ui]||'en-GB'"%(c,c)) not in s and ("%s:'%s',"%(c,c)) not in s[s.index("const loc={ur:'ur'"):s.index("const loc={ur:'ur'")+400]:
        s=s.replace("}[ui]||'en-GB'",",%s:'%s'}[ui]||'en-GB'"%(c,c),1)
    # LANGS (settings sheet 11742)
    m=re.search(r"(const LANGS = \[\['ur', 'اردو'\].*?)\];",s)
    if m and "['%s'"%c not in m.group(1): s=s[:m.end(1)]+",['%s','%s']"%(c,XL[c])+s[m.end(1):]
# sorted pickers
def rebuild(pat,mk):
    global s
    m=re.search(pat,s);assert m,pat
    items=re.findall(r"\[[^\[\]]*\]",m.group(2))
    have={re.match(r"\['(\w+)'",x).group(1) for x in items}
    for c in codes:
        if c not in have: items.append(mk(c))
    code=lambda x:re.match(r"\['(\w+)'",x).group(1)
    head=[x for x in items if code(x) in ('ar','ur','rur','en')];head.sort(key=lambda x:['ar','ur','rur','en'].index(code(x)))
    tail=sorted([x for x in items if code(x) not in ('ar','ur','rur','en')],key=lambda x:LEN.get(code(x),code(x)))
    s=s[:m.start(2)]+','.join(head+tail)+s[m.end(2):]
rebuild(r"(const langs=\[)(.*?)(\];)",lambda c:"['%s','%s','%s']"%(c,XL[c],c))
rebuild(r"(const UI_LANGS=\[)(.*?)(\];)",lambda c:"['%s','%s']"%(c,XL[c]))
m=re.search(r"const LANG_EN=\{([^}]*)\}",s)
for c in codes:
    if re.search(r"\b%s:'"%c,m.group(1)) is None:
        s=s.replace("const LANG_EN={","const LANG_EN={%s:'%s',"%(c,LEN[c]),1)
# RTL interface (right-to-left scripts)
s=re.sub(r"ui\s*===\s*'ps'(?!\s*\|\|\s*ui\s*===\s*'ckb')",lambda m:m.group(0)+" || ui === 'ckb' || ui === 'ug' || ui === 'sd'" if ' ' in m.group(0) else m.group(0)+"||ui==='ckb'||ui==='ug'||ui==='sd'",s)
s=s.replace("&&ui!=='fa'&&ui!=='ps')","&&ui!=='fa'&&ui!=='ps'&&ui!=='ckb'&&ui!=='ug'&&ui!=='sd')") if "ui!=='ckb'" not in s else s
open('index.html','w',encoding='utf-8').write(s)
print('wired',codes,len(s))
