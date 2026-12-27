import json,re,collections,os
UR=os.environ.get('HAQ_UR','/tmp/us/urdu sharah')
PS=os.environ.get('HAQ_PS','/tmp/ps/pashto sharah')
D=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
def load(base):
    out=[];fm=[]
    for v in range(1,12):
        d=json.load(open(base%v,encoding='utf8'))
        for x in d['hadith']:x['_v']=v;out.append(x)
        for x in d['front_matter']:x['_v']=v;fm.append(x)
    return out,fm
U,UF=load(UR+'/Al_Haq_Ul_Sareeh_Vol__%d_Urdu_Final.json')
P,PF=load(PS+'/Al_Haq_Ul_Sareeh_Vol__%d_Pashto_Final.json')

import sys;sys.path.insert(0,os.path.dirname(__file__))
import style
TXT=('urdu','pashto','sharh','takhrij','arabic_note','text','title','body','content','heading')
def _apply(rows,lang):
    for r in rows:
        for k,v in list(r.items()):
            if k in('arabic','_v','number','mishkat_number') or not isinstance(v,str):continue
            if k=='takhrij' and lang=='ur':r[k]=style.fix_takhrij(v)
            else:r[k]=style.fix(v,lang)
        if isinstance(r.get('footnotes'),list):
            r['footnotes']=[style.fix(x,lang) if isinstance(x,str) else x for x in r['footnotes']]
if not os.environ.get('HAQ_RAW'):
    _apply(U,'ur');_apply(UF,'ur');_apply(P,'ps');_apply(PF,'ps')
